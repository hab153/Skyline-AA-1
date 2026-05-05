# CELL 1 (Repeat for Cells 2-50, changing batch number)
import json

# PASTE YOUR 60 EXAMPLES HERE
# Example format:
new_async_puzzles = [
    {
        "user": "fetch('/api/orders')\n  .then(res => res.json())\n  .then(commentData => {\n    render(commentData);\n  })\n  .catch(err => console.error(err));",
        "assistant": "<thought>\n`fetch()` only rejects on network-level failures (no connection, DNS failure, etc.). HTTP error responses like 404 or 500 resolve successfully! Without checking `res.ok`, a 404 response would still call `res.json()` (which may return an error object) and pass it to `render()`. Always check `res.ok` and throw manually for HTTP errors so `.catch()` handles them correctly.\n</thought>\nfetch('/api/orders')\n  .then(res => {\n    if (!res.ok) throw new Error(`HTTP error: ${res.status}`);\n    return res.json();\n  })\n  .then(commentData => {\n    render(commentData);\n  })\n  .catch(err => console.error(err));"
    },
    {
        "user": "fetch('/api/friends')\n  .then(res => res.json())\n  .then(commentData => {\n    console.log(commentData);\n  });",
        "assistant": "<thought>\nThis Promise chain has no .catch() handler. If the network request fails or res.json() throws (e.g., non-JSON response), the rejection is silently swallowed \u2014 a hidden bug that is hard to trace. Always terminate fetch chains with .catch().\n</thought>\nfetch('/api/friends')\n  .then(res => res.json())\n  .then(commentData => {\n    console.log(commentData);\n  })\n  .catch(err => console.error('Request failed:', err));"
    },
    {
        "user": "Promise.all([\n  fetch('/api/teams').then(r => r.json()),\n  fetch('/api/payments').then(r => r.json())\n]).then(([report, profile]) => {\n  console.log(report, profile);\n});",
        "assistant": "<thought>\n`Promise.all()` rejects immediately if any of the input Promises rejects (fail-fast behaviour). Without a `.catch()`, a single network failure causes an unhandled rejection that crashes silently in older environments or throws an UnhandledPromiseRejection warning in Node.js. Always attach `.catch()` to `Promise.all()` chains.\n</thought>\nPromise.all([\n  fetch('/api/teams').then(r => r.json()),\n  fetch('/api/payments').then(r => r.json())\n]).then(([report, profile]) => {\n  console.log(report, profile);\n}).catch(err => console.error('One or more requests failed:', err));"
    },
    {
        "user": "Promise.all([\n  fetch('/api/posts').then(r => r.json()),\n  fetch('/api/reports').then(r => r.json())\n]).then(([team, comment]) => {\n  console.log(team, comment);\n});",
        "assistant": "<thought>\n`Promise.all()` rejects immediately if any of the input Promises rejects (fail-fast behaviour). Without a `.catch()`, a single network failure causes an unhandled rejection that crashes silently in older environments or throws an UnhandledPromiseRejection warning in Node.js. Always attach `.catch()` to `Promise.all()` chains.\n</thought>\nPromise.all([\n  fetch('/api/posts').then(r => r.json()),\n  fetch('/api/reports').then(r => r.json())\n]).then(([team, comment]) => {\n  console.log(team, comment);\n}).catch(err => console.error('One or more requests failed:', err));"
    },
    {
        "user": "fetch('/api/cart')\n  .then(res => res.json())\n  .then(comment => {\n    if (comment.needsMore) {\n      fetch('/api/auth/login').then(r => r.json()); // forgot return\n    }\n    return comment;\n  })\n  .then(result => console.log(result))\n  .catch(err => console.error(err));",
        "assistant": "<thought>\nIn the conditional branch, `fetch('/api/auth/login')` is called but not returned. The `.then()` callback returns `undefined` from that branch (falling through without a value), and the chain continues before the second fetch resolves. The outer `.catch()` also won't catch errors from the inner fetch. Add `return` before the conditional `fetch(...)` so the chain waits for it.\n</thought>\nfetch('/api/cart')\n  .then(res => res.json())\n  .then(comment => {\n    if (comment.needsMore) {\n      return fetch('/api/auth/login').then(r => r.json());\n    }\n    return comment;\n  })\n  .then(result => console.log(result))\n  .catch(err => console.error(err));"
    },
    {
        "user": "Promise.race([\n  fetch('/api/cart').then(r => r.json()),\n  new Promise((_, reject) => setTimeout(() => reject(new Error('Timeout')), 5000))\n]).then(data => {\n  console.log(data);\n});",
        "assistant": "<thought>\n`Promise.race()` settles with whichever Promise settles first \u2014 if that's the timeout rejection, the race rejects. Without `.catch()`, this becomes an unhandled Promise rejection. Always add `.catch()` to `Promise.race()` since the reject branch is often intentional (e.g., timeout) and must be handled explicitly.\n</thought>\nPromise.race([\n  fetch('/api/cart').then(r => r.json()),\n  new Promise((_, reject) => setTimeout(() => reject(new Error('Timeout')), 5000))\n]).then(data => {\n  console.log(data);\n}).catch(err => console.error('Race failed:', err));"
    },
    {
        "user": "function getInvoice() {\n  return new Promise((resolve, reject) => {\n    fetch('/api/tags')\n      .then(res => res.json())\n      .then(data => resolve(data))\n      .catch(err => reject(err));\n  });\n}",
        "assistant": "<thought>\nThis is the 'explicit Promise constructor anti-pattern'. `fetch()` already returns a Promise \u2014 wrapping it in `new Promise(...)` adds unnecessary boilerplate and introduces risk: if the inner `.then()` throws before calling `resolve`, the outer Promise may hang forever. Simply return the existing Promise chain directly.\n</thought>\nfunction getInvoice() {\n  return fetch('/api/tags').then(res => res.json());\n}"
    },
    {
        "user": "function loadSettings(teamId) {\n  const p = fetch(`/api/subscriptions/${teamId}`).then(res => res.json());\n  // p is never returned or used\n}",
        "assistant": "<thought>\nThe Promise is assigned to `p` but never returned or consumed. This is a 'floating Promise' \u2014 the fetch runs fire-and-forget with no way for callers to know when it completes, whether it succeeded, or to handle errors. Return the Promise from the function and add proper error handling.\n</thought>\nfunction loadSettings(teamId) {\n  return fetch(`/api/subscriptions/${teamId}`)\n    .then(res => res.json())\n    .catch(err => {\n      console.error('Failed to fetch:', err);\n      throw err;\n    });\n}"
    },
    {
        "user": "fetch('/api/media/upload')\n  .then(res => res.json())\n  .then(profileData => {\n    setTimeout(() => {\n      throw new Error('Processing failed');\n    }, 100);\n  })\n  .catch(err => console.error('Caught:', err));",
        "assistant": "<thought>\nThrowing inside an asynchronous callback like `setTimeout` is not caught by the Promise chain's `.catch()`. The throw escapes the Promise context entirely and becomes an uncaught exception. To propagate async errors through the chain, wrap the async work in a `new Promise` and call `reject()` when something goes wrong.\n</thought>\nfetch('/api/media/upload')\n  .then(res => res.json())\n  .then(profileData => {\n    return new Promise((resolve, reject) => {\n      setTimeout(() => {\n        try {\n          // do processing\n          resolve();\n        } catch (e) {\n          reject(e);\n        }\n      }, 100);\n    });\n  })\n  .catch(err => console.error('Caught:', err));"
    },
    {
        "user": "function loadFeed() {\n  fetch('/api/followers')\n    .then(res => res.json())\n    .then(teamData => {\n      return teamData;\n    })\n    .catch(err => console.error(err));\n}\n\nloadFeed().then(data => console.log(data));",
        "assistant": "<thought>\n`loadFeed()` does not return the Promise it creates. The caller calls `loadFeed().then(...)`, but since `loadFeed` returns `undefined`, this throws `TypeError: Cannot read properties of undefined (reading 'then')`. The fix is simple: add `return` before `fetch(...)` so the function returns the Promise chain to its caller.\n</thought>\nfunction loadFeed() {\n  return fetch('/api/followers')\n    .then(res => res.json())\n    .then(teamData => {\n      return teamData;\n    })\n    .catch(err => console.error(err));\n}\n\nloadFeed().then(data => console.log(data));"
    },
    {
        "user": "function loadFeed(userId) {\n  const p = fetch(`/api/friends/${userId}`).then(res => res.json());\n  // p is never returned or used\n}",
        "assistant": "<thought>\nThe Promise is assigned to `p` but never returned or consumed. This is a 'floating Promise' \u2014 the fetch runs fire-and-forget with no way for callers to know when it completes, whether it succeeded, or to handle errors. Return the Promise from the function and add proper error handling.\n</thought>\nfunction loadFeed(userId) {\n  return fetch(`/api/friends/${userId}`)\n    .then(res => res.json())\n    .catch(err => {\n      console.error('Failed to fetch:', err);\n      throw err;\n    });\n}"
    },
    {
        "user": "fetch('/api/cart')\n  .then(res => res.json())\n  .then(teamData => {\n    console.log(teamData);\n  });",
        "assistant": "<thought>\nThis Promise chain has no .catch() handler. If the network request fails or res.json() throws (e.g., non-JSON response), the rejection is silently swallowed \u2014 a hidden bug that is hard to trace. Always terminate fetch chains with .catch().\n</thought>\nfetch('/api/cart')\n  .then(res => res.json())\n  .then(teamData => {\n    console.log(teamData);\n  })\n  .catch(err => console.error('Request failed:', err));"
    },
    {
        "user": "fetch('/api/teams')\n  .then(res => res.json())\n  .then(commentData => {\n    const transformed = { ...commentData, fetched: true };\n  })\n  .then(result => {\n    console.log(result); // undefined!\n  })\n  .catch(err => console.error(err));",
        "assistant": "<thought>\nThe second `.then()` uses a block-body arrow function (`=> { ... }`). Unlike concise arrow functions (`=> expression`), block bodies require an explicit `return` statement. Without it, the callback implicitly returns `undefined`, so the next `.then()` receives `undefined` instead of the `transformed` object. Add `return transformed;` before closing the block.\n</thought>\nfetch('/api/teams')\n  .then(res => res.json())\n  .then(commentData => {\n    const transformed = { ...commentData, fetched: true };\n    return transformed;\n  })\n  .then(result => {\n    console.log(result);\n  })\n  .catch(err => console.error(err));"
    },
    {
        "user": "fetch('/api/ratings')\n  .then(res => res.json())\n  .then(settingsData => {\n    render(settingsData);\n  })\n  .catch(err => console.error(err));",
        "assistant": "<thought>\n`fetch()` only rejects on network-level failures (no connection, DNS failure, etc.). HTTP error responses like 404 or 500 resolve successfully! Without checking `res.ok`, a 404 response would still call `res.json()` (which may return an error object) and pass it to `render()`. Always check `res.ok` and throw manually for HTTP errors so `.catch()` handles them correctly.\n</thought>\nfetch('/api/ratings')\n  .then(res => {\n    if (!res.ok) throw new Error(`HTTP error: ${res.status}`);\n    return res.json();\n  })\n  .then(settingsData => {\n    render(settingsData);\n  })\n  .catch(err => console.error(err));"
    },
    {
        "user": "fetch('/api/auth/login')\n  .then(res => res.json())\n  .then(commentData => {\n    const transformed = { ...commentData, fetched: true };\n  })\n  .then(result => {\n    console.log(result); // undefined!\n  })\n  .catch(err => console.error(err));",
        "assistant": "<thought>\nThe second `.then()` uses a block-body arrow function (`=> { ... }`). Unlike concise arrow functions (`=> expression`), block bodies require an explicit `return` statement. Without it, the callback implicitly returns `undefined`, so the next `.then()` receives `undefined` instead of the `transformed` object. Add `return transformed;` before closing the block.\n</thought>\nfetch('/api/auth/login')\n  .then(res => res.json())\n  .then(commentData => {\n    const transformed = { ...commentData, fetched: true };\n    return transformed;\n  })\n  .then(result => {\n    console.log(result);\n  })\n  .catch(err => console.error(err));"
    },
    {
        "user": "fetch('/api/roles')\n  .then(res => res.json())\n  .catch(err => console.error('Error:', err))\n  .then(itemData => {\n    updateUI(itemData);\n  });",
        "assistant": "<thought>\nPlacing `.catch()` before the final `.then()` means the `.then()` runs even when an error occurs \u2014 `.catch()` handles the rejection and returns a resolved Promise (with `undefined`), and the subsequent `.then()` receives that `undefined`. `updateUI(undefined)` is almost certainly a bug. Move `.catch()` to the end so it only fires on genuine errors and doesn't allow the success handler to run on failed requests.\n</thought>\nfetch('/api/roles')\n  .then(res => res.json())\n  .then(itemData => {\n    updateUI(itemData);\n  })\n  .catch(err => console.error('Error:', err));"
    },
    {
        "user": "fetch('/api/payments')\n  .then(res => res.json())\n  .catch(err => console.error('Error:', err))\n  .then(postData => {\n    updateUI(postData);\n  });",
        "assistant": "<thought>\nPlacing `.catch()` before the final `.then()` means the `.then()` runs even when an error occurs \u2014 `.catch()` handles the rejection and returns a resolved Promise (with `undefined`), and the subsequent `.then()` receives that `undefined`. `updateUI(undefined)` is almost certainly a bug. Move `.catch()` to the end so it only fires on genuine errors and doesn't allow the success handler to run on failed requests.\n</thought>\nfetch('/api/payments')\n  .then(res => res.json())\n  .then(postData => {\n    updateUI(postData);\n  })\n  .catch(err => console.error('Error:', err));"
    },
    {
        "user": "fetch('/api/invoices')\n  .then(res => res.json())\n  .then(teamData => {\n    render(teamData);\n  })\n  .catch(err => console.error(err));",
        "assistant": "<thought>\n`fetch()` only rejects on network-level failures (no connection, DNS failure, etc.). HTTP error responses like 404 or 500 resolve successfully! Without checking `res.ok`, a 404 response would still call `res.json()` (which may return an error object) and pass it to `render()`. Always check `res.ok` and throw manually for HTTP errors so `.catch()` handles them correctly.\n</thought>\nfetch('/api/invoices')\n  .then(res => {\n    if (!res.ok) throw new Error(`HTTP error: ${res.status}`);\n    return res.json();\n  })\n  .then(teamData => {\n    render(teamData);\n  })\n  .catch(err => console.error(err));"
    },
    {
        "user": "function getInvoice(teamId) {\n  fetch(`/api/friends/${teamId}`)\n    .then(res => res.json())\n    .then(teamData => {\n      console.log(teamData);\n    })\n    .catch(err => console.error(err));\n}",
        "assistant": "<thought>\nThe function 'getInvoice' performs a fetch but does not return the resulting Promise. Any caller using `getInvoice(teamId).then(...)` or `await getInvoice(...)` will receive `undefined` instead of the resolved value. The fix is to add `return` before the fetch call, and also return the value inside the inner `.then()` so it propagates through the chain.\n</thought>\nfunction getInvoice(teamId) {\n  return fetch(`/api/friends/${teamId}`)\n    .then(res => res.json())\n    .then(teamData => {\n      console.log(teamData);\n      return teamData;\n    })\n    .catch(err => console.error(err));\n}"
    },
    {
        "user": "function submitForm() {\n  return fetch('/api/teams')\n    .then(res => res.json())\n    .catch(err => {\n      console.error(err);\n    });\n}\n\nsubmitForm().then(data => {\n  console.log(data.name);\n});",
        "assistant": "<thought>\nThe `.catch()` logs the error but does not re-throw it. This converts a rejected Promise into a resolved one (with value `undefined`). The caller's `.then()` then runs and tries to access `data.name` on `undefined`, causing a TypeError. Either re-throw the error inside `.catch()` or return a sensible default value so callers can handle failures properly.\n</thought>\nfunction submitForm() {\n  return fetch('/api/teams')\n    .then(res => res.json())\n    .catch(err => {\n      console.error(err);\n      throw err; // re-throw so callers know the operation failed\n    });\n}\n\nsubmitForm().then(data => {\n  console.log(data.name);\n}).catch(err => console.error('Caught in caller:', err));"
    },
    {
        "user": "Promise.race([\n  fetch('/api/reviews').then(r => r.json()),\n  new Promise((_, reject) => setTimeout(() => reject(new Error('Timeout')), 5000))\n]).then(data => {\n  console.log(data);\n});",
        "assistant": "<thought>\n`Promise.race()` settles with whichever Promise settles first \u2014 if that's the timeout rejection, the race rejects. Without `.catch()`, this becomes an unhandled Promise rejection. Always add `.catch()` to `Promise.race()` since the reject branch is often intentional (e.g., timeout) and must be handled explicitly.\n</thought>\nPromise.race([\n  fetch('/api/reviews').then(r => r.json()),\n  new Promise((_, reject) => setTimeout(() => reject(new Error('Timeout')), 5000))\n]).then(data => {\n  console.log(data);\n}).catch(err => console.error('Race failed:', err));"
    },
    {
        "user": "fetch('/api/posts')\n  .then(res => res.json())\n  .then(feedData => {\n    render(feedData);\n  })\n  .catch(err => console.error(err));",
        "assistant": "<thought>\n`fetch()` only rejects on network-level failures (no connection, DNS failure, etc.). HTTP error responses like 404 or 500 resolve successfully! Without checking `res.ok`, a 404 response would still call `res.json()` (which may return an error object) and pass it to `render()`. Always check `res.ok` and throw manually for HTTP errors so `.catch()` handles them correctly.\n</thought>\nfetch('/api/posts')\n  .then(res => {\n    if (!res.ok) throw new Error(`HTTP error: ${res.status}`);\n    return res.json();\n  })\n  .then(feedData => {\n    render(feedData);\n  })\n  .catch(err => console.error(err));"
    },
    {
        "user": "Promise.all([\n  fetch('/api/reviews').then(r => r.json()),\n  fetch('/api/orders').then(r => r.json())\n]).then(([team, team]) => {\n  console.log(team, team);\n});",
        "assistant": "<thought>\n`Promise.all()` rejects immediately if any of the input Promises rejects (fail-fast behaviour). Without a `.catch()`, a single network failure causes an unhandled rejection that crashes silently in older environments or throws an UnhandledPromiseRejection warning in Node.js. Always attach `.catch()` to `Promise.all()` chains.\n</thought>\nPromise.all([\n  fetch('/api/reviews').then(r => r.json()),\n  fetch('/api/orders').then(r => r.json())\n]).then(([team, team]) => {\n  console.log(team, team);\n}).catch(err => console.error('One or more requests failed:', err));"
    },
    {
        "user": "function getInvoice() {\n  fetch('/api/reports')\n    .then(res => res.json())\n    .then(notifData => {\n      return notifData;\n    })\n    .catch(err => console.error(err));\n}\n\ngetInvoice().then(data => console.log(data));",
        "assistant": "<thought>\n`getInvoice()` does not return the Promise it creates. The caller calls `getInvoice().then(...)`, but since `getInvoice` returns `undefined`, this throws `TypeError: Cannot read properties of undefined (reading 'then')`. The fix is simple: add `return` before `fetch(...)` so the function returns the Promise chain to its caller.\n</thought>\nfunction getInvoice() {\n  return fetch('/api/reports')\n    .then(res => res.json())\n    .then(notifData => {\n      return notifData;\n    })\n    .catch(err => console.error(err));\n}\n\ngetInvoice().then(data => console.log(data));"
    },
    {
        "user": "fetch('/api/reports')\n  .then(res => res.json())\n  .then(userData => {\n    const transformed = { ...userData, fetched: true };\n  })\n  .then(result => {\n    console.log(result); // undefined!\n  })\n  .catch(err => console.error(err));",
        "assistant": "<thought>\nThe second `.then()` uses a block-body arrow function (`=> { ... }`). Unlike concise arrow functions (`=> expression`), block bodies require an explicit `return` statement. Without it, the callback implicitly returns `undefined`, so the next `.then()` receives `undefined` instead of the `transformed` object. Add `return transformed;` before closing the block.\n</thought>\nfetch('/api/reports')\n  .then(res => res.json())\n  .then(userData => {\n    const transformed = { ...userData, fetched: true };\n    return transformed;\n  })\n  .then(result => {\n    console.log(result);\n  })\n  .catch(err => console.error(err));"
    },
    {
        "user": "fetch('/api/products')\n  .then(res => {\n    res.json();\n  })\n  .then(orderData => {\n    console.log(orderData);\n  })\n  .catch(err => console.error(err));",
        "assistant": "<thought>\nThe first `.then()` callback calls `res.json()` but does not return it. `res.json()` itself returns a Promise \u2014 by not returning it, the chain receives `undefined` in the next `.then()` instead of the parsed JSON. Always `return` Promises from intermediate `.then()` callbacks so the chain waits for them to resolve.\n</thought>\nfetch('/api/products')\n  .then(res => {\n    return res.json();\n  })\n  .then(orderData => {\n    console.log(orderData);\n  })\n  .catch(err => console.error(err));"
    },
    {
        "user": "fetch('/api/messages')\n  .then(res => res.json())\n  .then(reportData => {\n    console.log(reportData);\n  });",
        "assistant": "<thought>\nThis Promise chain has no .catch() handler. If the network request fails or res.json() throws (e.g., non-JSON response), the rejection is silently swallowed \u2014 a hidden bug that is hard to trace. Always terminate fetch chains with .catch().\n</thought>\nfetch('/api/messages')\n  .then(res => res.json())\n  .then(reportData => {\n    console.log(reportData);\n  })\n  .catch(err => console.error('Request failed:', err));"
    },
    {
        "user": "fetch('/api/projects')\n  .then(res => res.json())\n  .then(messageData => {\n    render(messageData);\n  })\n  .catch(err => console.error(err));",
        "assistant": "<thought>\n`fetch()` only rejects on network-level failures (no connection, DNS failure, etc.). HTTP error responses like 404 or 500 resolve successfully! Without checking `res.ok`, a 404 response would still call `res.json()` (which may return an error object) and pass it to `render()`. Always check `res.ok` and throw manually for HTTP errors so `.catch()` handles them correctly.\n</thought>\nfetch('/api/projects')\n  .then(res => {\n    if (!res.ok) throw new Error(`HTTP error: ${res.status}`);\n    return res.json();\n  })\n  .then(messageData => {\n    render(messageData);\n  })\n  .catch(err => console.error(err));"
    },
    {
        "user": "fetch('/api/products')\n  .then(res => {\n    res.json();\n  })\n  .then(messageData => {\n    console.log(messageData);\n  })\n  .catch(err => console.error(err));",
        "assistant": "<thought>\nThe first `.then()` callback calls `res.json()` but does not return it. `res.json()` itself returns a Promise \u2014 by not returning it, the chain receives `undefined` in the next `.then()` instead of the parsed JSON. Always `return` Promises from intermediate `.then()` callbacks so the chain waits for them to resolve.\n</thought>\nfetch('/api/products')\n  .then(res => {\n    return res.json();\n  })\n  .then(messageData => {\n    console.log(messageData);\n  })\n  .catch(err => console.error(err));"
    },
    {
        "user": "fetch('/api/posts')\n  .then(res => res.json())\n  .then(feedData => {\n    const transformed = { ...feedData, fetched: true };\n  })\n  .then(result => {\n    console.log(result); // undefined!\n  })\n  .catch(err => console.error(err));",
        "assistant": "<thought>\nThe second `.then()` uses a block-body arrow function (`=> { ... }`). Unlike concise arrow functions (`=> expression`), block bodies require an explicit `return` statement. Without it, the callback implicitly returns `undefined`, so the next `.then()` receives `undefined` instead of the `transformed` object. Add `return transformed;` before closing the block.\n</thought>\nfetch('/api/posts')\n  .then(res => res.json())\n  .then(feedData => {\n    const transformed = { ...feedData, fetched: true };\n    return transformed;\n  })\n  .then(result => {\n    console.log(result);\n  })\n  .catch(err => console.error(err));"
    },
    {
        "user": "fetch('/api/projects')\n  .then(res => res.json())\n  .then(feed => {\n    if (feed.needsMore) {\n      fetch('/api/tags').then(r => r.json()); // forgot return\n    }\n    return feed;\n  })\n  .then(result => console.log(result))\n  .catch(err => console.error(err));",
        "assistant": "<thought>\nIn the conditional branch, `fetch('/api/tags')` is called but not returned. The `.then()` callback returns `undefined` from that branch (falling through without a value), and the chain continues before the second fetch resolves. The outer `.catch()` also won't catch errors from the inner fetch. Add `return` before the conditional `fetch(...)` so the chain waits for it.\n</thought>\nfetch('/api/projects')\n  .then(res => res.json())\n  .then(feed => {\n    if (feed.needsMore) {\n      return fetch('/api/tags').then(r => r.json());\n    }\n    return feed;\n  })\n  .then(result => console.log(result))\n  .catch(err => console.error(err));"
    },
    {
        "user": "function getReviews() {\n  fetch('/api/ratings')\n    .then(res => res.json())\n    .then(commentData => {\n      return commentData;\n    })\n    .catch(err => console.error(err));\n}\n\ngetReviews().then(data => console.log(data));",
        "assistant": "<thought>\n`getReviews()` does not return the Promise it creates. The caller calls `getReviews().then(...)`, but since `getReviews` returns `undefined`, this throws `TypeError: Cannot read properties of undefined (reading 'then')`. The fix is simple: add `return` before `fetch(...)` so the function returns the Promise chain to its caller.\n</thought>\nfunction getReviews() {\n  return fetch('/api/ratings')\n    .then(res => res.json())\n    .then(commentData => {\n      return commentData;\n    })\n    .catch(err => console.error(err));\n}\n\ngetReviews().then(data => console.log(data));"
    },
    {
        "user": "function fetchUser(invoiceId) {\n  const p = fetch(`/api/tags/${invoiceId}`).then(res => res.json());\n  // p is never returned or used\n}",
        "assistant": "<thought>\nThe Promise is assigned to `p` but never returned or consumed. This is a 'floating Promise' \u2014 the fetch runs fire-and-forget with no way for callers to know when it completes, whether it succeeded, or to handle errors. Return the Promise from the function and add proper error handling.\n</thought>\nfunction fetchUser(invoiceId) {\n  return fetch(`/api/tags/${invoiceId}`)\n    .then(res => res.json())\n    .catch(err => {\n      console.error('Failed to fetch:', err);\n      throw err;\n    });\n}"
    },
    {
        "user": "const teamIds = [1, 2, 3, 4, 5];\nPromise.all(teamIds.map(id => {\n  fetch(`/api/tasks/${id}`).then(r => r.json());\n})).then(results => {\n  console.log(results);\n}).catch(err => console.error(err));",
        "assistant": "<thought>\nThe `.map()` callback uses a block body but doesn't `return` the fetch Promise. Each callback implicitly returns `undefined`, so `Promise.all` receives an array of `undefined` values and resolves immediately without waiting for any fetch to complete. `results` will be `[undefined, undefined, undefined, ...]`. Add `return` before `fetch(...)` inside the map callback.\n</thought>\nconst teamIds = [1, 2, 3, 4, 5];\nPromise.all(teamIds.map(id => {\n  return fetch(`/api/tasks/${id}`).then(r => r.json());\n})).then(results => {\n  console.log(results);\n}).catch(err => console.error(err));"
    },
    {
        "user": "fetch('/api/subscriptions')\n  .then(res => res.json())\n  .then(notifData => {\n    const transformed = { ...notifData, fetched: true };\n  })\n  .then(result => {\n    console.log(result); // undefined!\n  })\n  .catch(err => console.error(err));",
        "assistant": "<thought>\nThe second `.then()` uses a block-body arrow function (`=> { ... }`). Unlike concise arrow functions (`=> expression`), block bodies require an explicit `return` statement. Without it, the callback implicitly returns `undefined`, so the next `.then()` receives `undefined` instead of the `transformed` object. Add `return transformed;` before closing the block.\n</thought>\nfetch('/api/subscriptions')\n  .then(res => res.json())\n  .then(notifData => {\n    const transformed = { ...notifData, fetched: true };\n    return transformed;\n  })\n  .then(result => {\n    console.log(result);\n  })\n  .catch(err => console.error(err));"
    },
    {
        "user": "fetch('/api/projects')\n  .then(res => res.json())\n  .then(teamData => {\n    console.log(teamData);\n  });",
        "assistant": "<thought>\nThis Promise chain has no .catch() handler. If the network request fails or res.json() throws (e.g., non-JSON response), the rejection is silently swallowed \u2014 a hidden bug that is hard to trace. Always terminate fetch chains with .catch().\n</thought>\nfetch('/api/projects')\n  .then(res => res.json())\n  .then(teamData => {\n    console.log(teamData);\n  })\n  .catch(err => console.error('Request failed:', err));"
    },
    {
        "user": "fetch('/api/teams')\n  .then(res => res.json())\n  .then(report => {\n    fetch(`/api/payments/${report.id}`)\n      .then(res2 => res2.json())\n      .then(order => {\n        console.log(order);\n      });\n  })\n  .catch(err => console.error(err));",
        "assistant": "<thought>\nThis is the classic 'Promise nesting' anti-pattern (sometimes called 'Promise hell'). The inner `fetch` is not returned from the outer `.then()`, so the outer chain does not wait for it \u2014 the `.catch()` won't catch errors from the inner fetch, and the chain's resolved value is `undefined`. Flatten by returning the inner fetch and continuing with chained `.then()` calls at the top level.\n</thought>\nfetch('/api/teams')\n  .then(res => res.json())\n  .then(report => {\n    return fetch(`/api/payments/${report.id}`);\n  })\n  .then(res2 => res2.json())\n  .then(order => {\n    console.log(order);\n  })\n  .catch(err => console.error(err));"
    },
    {
        "user": "fetch('/api/friends')\n  .then(res => {\n    res.json();\n  })\n  .then(itemData => {\n    console.log(itemData);\n  })\n  .catch(err => console.error(err));",
        "assistant": "<thought>\nThe first `.then()` callback calls `res.json()` but does not return it. `res.json()` itself returns a Promise \u2014 by not returning it, the chain receives `undefined` in the next `.then()` instead of the parsed JSON. Always `return` Promises from intermediate `.then()` callbacks so the chain waits for them to resolve.\n</thought>\nfetch('/api/friends')\n  .then(res => {\n    return res.json();\n  })\n  .then(itemData => {\n    console.log(itemData);\n  })\n  .catch(err => console.error(err));"
    },
    {
        "user": "fetch('/api/invoices')\n  .then(res => res.json())\n  .then(report => {\n    if (report.needsMore) {\n      fetch('/api/reviews').then(r => r.json()); // forgot return\n    }\n    return report;\n  })\n  .then(result => console.log(result))\n  .catch(err => console.error(err));",
        "assistant": "<thought>\nIn the conditional branch, `fetch('/api/reviews')` is called but not returned. The `.then()` callback returns `undefined` from that branch (falling through without a value), and the chain continues before the second fetch resolves. The outer `.catch()` also won't catch errors from the inner fetch. Add `return` before the conditional `fetch(...)` so the chain waits for it.\n</thought>\nfetch('/api/invoices')\n  .then(res => res.json())\n  .then(report => {\n    if (report.needsMore) {\n      return fetch('/api/reviews').then(r => r.json());\n    }\n    return report;\n  })\n  .then(result => console.log(result))\n  .catch(err => console.error(err));"
    },
    {
        "user": "fetch('/api/categories')\n  .then(res => res.json())\n  .catch(err => console.error('Error:', err))\n  .then(reportData => {\n    updateUI(reportData);\n  });",
        "assistant": "<thought>\nPlacing `.catch()` before the final `.then()` means the `.then()` runs even when an error occurs \u2014 `.catch()` handles the rejection and returns a resolved Promise (with `undefined`), and the subsequent `.then()` receives that `undefined`. `updateUI(undefined)` is almost certainly a bug. Move `.catch()` to the end so it only fires on genuine errors and doesn't allow the success handler to run on failed requests.\n</thought>\nfetch('/api/categories')\n  .then(res => res.json())\n  .then(reportData => {\n    updateUI(reportData);\n  })\n  .catch(err => console.error('Error:', err));"
    },
    {
        "user": "const taskIds = [1, 2, 3, 4, 5];\nPromise.all(taskIds.map(id => {\n  fetch(`/api/notifications/${id}`).then(r => r.json());\n})).then(results => {\n  console.log(results);\n}).catch(err => console.error(err));",
        "assistant": "<thought>\nThe `.map()` callback uses a block body but doesn't `return` the fetch Promise. Each callback implicitly returns `undefined`, so `Promise.all` receives an array of `undefined` values and resolves immediately without waiting for any fetch to complete. `results` will be `[undefined, undefined, undefined, ...]`. Add `return` before `fetch(...)` inside the map callback.\n</thought>\nconst taskIds = [1, 2, 3, 4, 5];\nPromise.all(taskIds.map(id => {\n  return fetch(`/api/notifications/${id}`).then(r => r.json());\n})).then(results => {\n  console.log(results);\n}).catch(err => console.error(err));"
    },
    {
        "user": "Promise.all([\n  fetch('/api/projects').then(r => r.json()),\n  fetch('/api/tags').then(r => r.json())\n]).then(([team, notif]) => {\n  console.log(team, notif);\n});",
        "assistant": "<thought>\n`Promise.all()` rejects immediately if any of the input Promises rejects (fail-fast behaviour). Without a `.catch()`, a single network failure causes an unhandled rejection that crashes silently in older environments or throws an UnhandledPromiseRejection warning in Node.js. Always attach `.catch()` to `Promise.all()` chains.\n</thought>\nPromise.all([\n  fetch('/api/projects').then(r => r.json()),\n  fetch('/api/tags').then(r => r.json())\n]).then(([team, notif]) => {\n  console.log(team, notif);\n}).catch(err => console.error('One or more requests failed:', err));"
    },
    {
        "user": "fetch('/api/feed')\n  .then(res => res.json())\n  .then(userData => {\n    setTimeout(() => {\n      throw new Error('Processing failed');\n    }, 100);\n  })\n  .catch(err => console.error('Caught:', err));",
        "assistant": "<thought>\nThrowing inside an asynchronous callback like `setTimeout` is not caught by the Promise chain's `.catch()`. The throw escapes the Promise context entirely and becomes an uncaught exception. To propagate async errors through the chain, wrap the async work in a `new Promise` and call `reject()` when something goes wrong.\n</thought>\nfetch('/api/feed')\n  .then(res => res.json())\n  .then(userData => {\n    return new Promise((resolve, reject) => {\n      setTimeout(() => {\n        try {\n          // do processing\n          resolve();\n        } catch (e) {\n          reject(e);\n        }\n      }, 100);\n    });\n  })\n  .catch(err => console.error('Caught:', err));"
    },
    {
        "user": "fetch('/api/cart')\n  .then(res => res.json())\n  .then(task => {\n    fetch(`/api/auth/login/${task.id}`)\n      .then(res2 => res2.json())\n      .then(task => {\n        console.log(task);\n      });\n  })\n  .catch(err => console.error(err));",
        "assistant": "<thought>\nThis is the classic 'Promise nesting' anti-pattern (sometimes called 'Promise hell'). The inner `fetch` is not returned from the outer `.then()`, so the outer chain does not wait for it \u2014 the `.catch()` won't catch errors from the inner fetch, and the chain's resolved value is `undefined`. Flatten by returning the inner fetch and continuing with chained `.then()` calls at the top level.\n</thought>\nfetch('/api/cart')\n  .then(res => res.json())\n  .then(task => {\n    return fetch(`/api/auth/login/${task.id}`);\n  })\n  .then(res2 => res2.json())\n  .then(task => {\n    console.log(task);\n  })\n  .catch(err => console.error(err));"
    },
    {
        "user": "fetch('/api/orders')\n  .then(res => res.json())\n  .then(notifData => {\n    console.log(notifData);\n  });",
        "assistant": "<thought>\nThis Promise chain has no .catch() handler. If the network request fails or res.json() throws (e.g., non-JSON response), the rejection is silently swallowed \u2014 a hidden bug that is hard to trace. Always terminate fetch chains with .catch().\n</thought>\nfetch('/api/orders')\n  .then(res => res.json())\n  .then(notifData => {\n    console.log(notifData);\n  })\n  .catch(err => console.error('Request failed:', err));"
    },
    {
        "user": "fetch('/api/subscriptions')\n  .then(res => {\n    res.json();\n  })\n  .then(reportData => {\n    console.log(reportData);\n  })\n  .catch(err => console.error(err));",
        "assistant": "<thought>\nThe first `.then()` callback calls `res.json()` but does not return it. `res.json()` itself returns a Promise \u2014 by not returning it, the chain receives `undefined` in the next `.then()` instead of the parsed JSON. Always `return` Promises from intermediate `.then()` callbacks so the chain waits for them to resolve.\n</thought>\nfetch('/api/subscriptions')\n  .then(res => {\n    return res.json();\n  })\n  .then(reportData => {\n    console.log(reportData);\n  })\n  .catch(err => console.error(err));"
    },
    {
        "user": "fetch('/api/subscriptions')\n  .then(res => res.json())\n  .then(team => {\n    if (team.needsMore) {\n      fetch('/api/analytics').then(r => r.json()); // forgot return\n    }\n    return team;\n  })\n  .then(result => console.log(result))\n  .catch(err => console.error(err));",
        "assistant": "<thought>\nIn the conditional branch, `fetch('/api/analytics')` is called but not returned. The `.then()` callback returns `undefined` from that branch (falling through without a value), and the chain continues before the second fetch resolves. The outer `.catch()` also won't catch errors from the inner fetch. Add `return` before the conditional `fetch(...)` so the chain waits for it.\n</thought>\nfetch('/api/subscriptions')\n  .then(res => res.json())\n  .then(team => {\n    if (team.needsMore) {\n      return fetch('/api/analytics').then(r => r.json());\n    }\n    return team;\n  })\n  .then(result => console.log(result))\n  .catch(err => console.error(err));"
    },
    {
        "user": "Promise.all([\n  fetch('/api/products').then(r => r.json()),\n  fetch('/api/roles').then(r => r.json())\n]).then(([order, task]) => {\n  console.log(order, task);\n});",
        "assistant": "<thought>\n`Promise.all()` rejects immediately if any of the input Promises rejects (fail-fast behaviour). Without a `.catch()`, a single network failure causes an unhandled rejection that crashes silently in older environments or throws an UnhandledPromiseRejection warning in Node.js. Always attach `.catch()` to `Promise.all()` chains.\n</thought>\nPromise.all([\n  fetch('/api/products').then(r => r.json()),\n  fetch('/api/roles').then(r => r.json())\n]).then(([order, task]) => {\n  console.log(order, task);\n}).catch(err => console.error('One or more requests failed:', err));"
    },
    {
        "user": "fetch('/api/messages')\n  .then(res => res.json())\n  .then(profileData => {\n    const transformed = { ...profileData, fetched: true };\n  })\n  .then(result => {\n    console.log(result); // undefined!\n  })\n  .catch(err => console.error(err));",
        "assistant": "<thought>\nThe second `.then()` uses a block-body arrow function (`=> { ... }`). Unlike concise arrow functions (`=> expression`), block bodies require an explicit `return` statement. Without it, the callback implicitly returns `undefined`, so the next `.then()` receives `undefined` instead of the `transformed` object. Add `return transformed;` before closing the block.\n</thought>\nfetch('/api/messages')\n  .then(res => res.json())\n  .then(profileData => {\n    const transformed = { ...profileData, fetched: true };\n    return transformed;\n  })\n  .then(result => {\n    console.log(result);\n  })\n  .catch(err => console.error(err));"
    },
    {
        "user": "Promise.race([\n  fetch('/api/dashboard').then(r => r.json()),\n  new Promise((_, reject) => setTimeout(() => reject(new Error('Timeout')), 5000))\n]).then(data => {\n  console.log(data);\n});",
        "assistant": "<thought>\n`Promise.race()` settles with whichever Promise settles first \u2014 if that's the timeout rejection, the race rejects. Without `.catch()`, this becomes an unhandled Promise rejection. Always add `.catch()` to `Promise.race()` since the reject branch is often intentional (e.g., timeout) and must be handled explicitly.\n</thought>\nPromise.race([\n  fetch('/api/dashboard').then(r => r.json()),\n  new Promise((_, reject) => setTimeout(() => reject(new Error('Timeout')), 5000))\n]).then(data => {\n  console.log(data);\n}).catch(err => console.error('Race failed:', err));"
    },
    # ... paste 59 more examples here ...
]

# Save to file
filename = 'batch_7.json' # Change to batch_2.json for Cell 2, etc.
with open(filename, 'w') as f:
    json.dump(new_async_puzzles, f)

print(f"✅ Saved {len(new_async_puzzles)} examples to {filename}")
