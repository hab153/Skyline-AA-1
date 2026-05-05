# CELL 1 (Repeat for Cells 2-50, changing batch number)
import json

# PASTE YOUR 60 EXAMPLES HERE
# Example format:
new_async_puzzles = [
    {
        "user": "function fetchCart(userId) {\n  fetch(`/api/posts/${userId}`)\n    .then(res => res.json())\n    .then(commentData => {\n      console.log(commentData);\n    })\n    .catch(err => console.error(err));\n}",
        "assistant": "<thought>\nThe function 'fetchCart' performs a fetch but does not return the resulting Promise. Any caller using `fetchCart(userId).then(...)` or `await fetchCart(...)` will receive `undefined` instead of the resolved value. The fix is to add `return` before the fetch call, and also return the value inside the inner `.then()` so it propagates through the chain.\n</thought>\nfunction fetchCart(userId) {\n  return fetch(`/api/posts/${userId}`)\n    .then(res => res.json())\n    .then(commentData => {\n      console.log(commentData);\n      return commentData;\n    })\n    .catch(err => console.error(err));\n}"
    },
    {
        "user": "fetch('/api/roles')\n  .then(res => res.json())\n  .then(postData => {\n    const transformed = { ...postData, fetched: true };\n  })\n  .then(result => {\n    console.log(result); // undefined!\n  })\n  .catch(err => console.error(err));",
        "assistant": "<thought>\nThe second `.then()` uses a block-body arrow function (`=> { ... }`). Unlike concise arrow functions (`=> expression`), block bodies require an explicit `return` statement. Without it, the callback implicitly returns `undefined`, so the next `.then()` receives `undefined` instead of the `transformed` object. Add `return transformed;` before closing the block.\n</thought>\nfetch('/api/roles')\n  .then(res => res.json())\n  .then(postData => {\n    const transformed = { ...postData, fetched: true };\n    return transformed;\n  })\n  .then(result => {\n    console.log(result);\n  })\n  .catch(err => console.error(err));"
    },
    {
        "user": "function getInvoice() {\n  return new Promise((resolve, reject) => {\n    fetch('/api/reviews')\n      .then(res => res.json())\n      .then(data => resolve(data))\n      .catch(err => reject(err));\n  });\n}",
        "assistant": "<thought>\nThis is the 'explicit Promise constructor anti-pattern'. `fetch()` already returns a Promise \u2014 wrapping it in `new Promise(...)` adds unnecessary boilerplate and introduces risk: if the inner `.then()` throws before calling `resolve`, the outer Promise may hang forever. Simply return the existing Promise chain directly.\n</thought>\nfunction getInvoice() {\n  return fetch('/api/reviews').then(res => res.json());\n}"
    },
    {
        "user": "function getInvoice() {\n  return fetch('/api/invoices')\n    .then(res => res.json())\n    .catch(err => {\n      console.error(err);\n    });\n}\n\ngetInvoice().then(data => {\n  console.log(data.name);\n});",
        "assistant": "<thought>\nThe `.catch()` logs the error but does not re-throw it. This converts a rejected Promise into a resolved one (with value `undefined`). The caller's `.then()` then runs and tries to access `data.name` on `undefined`, causing a TypeError. Either re-throw the error inside `.catch()` or return a sensible default value so callers can handle failures properly.\n</thought>\nfunction getInvoice() {\n  return fetch('/api/invoices')\n    .then(res => res.json())\n    .catch(err => {\n      console.error(err);\n      throw err; // re-throw so callers know the operation failed\n    });\n}\n\ngetInvoice().then(data => {\n  console.log(data.name);\n}).catch(err => console.error('Caught in caller:', err));"
    },
    {
        "user": "function updateProfile() {\n  fetch('/api/tasks')\n    .then(res => res.json())\n    .then(notifData => {\n      return notifData;\n    })\n    .catch(err => console.error(err));\n}\n\nupdateProfile().then(data => console.log(data));",
        "assistant": "<thought>\n`updateProfile()` does not return the Promise it creates. The caller calls `updateProfile().then(...)`, but since `updateProfile` returns `undefined`, this throws `TypeError: Cannot read properties of undefined (reading 'then')`. The fix is simple: add `return` before `fetch(...)` so the function returns the Promise chain to its caller.\n</thought>\nfunction updateProfile() {\n  return fetch('/api/tasks')\n    .then(res => res.json())\n    .then(notifData => {\n      return notifData;\n    })\n    .catch(err => console.error(err));\n}\n\nupdateProfile().then(data => console.log(data));"
    },
    {
        "user": "const userIds = [1, 2, 3, 4, 5];\nPromise.all(userIds.map(id => {\n  fetch(`/api/ratings/${id}`).then(r => r.json());\n})).then(results => {\n  console.log(results);\n}).catch(err => console.error(err));",
        "assistant": "<thought>\nThe `.map()` callback uses a block body but doesn't `return` the fetch Promise. Each callback implicitly returns `undefined`, so `Promise.all` receives an array of `undefined` values and resolves immediately without waiting for any fetch to complete. `results` will be `[undefined, undefined, undefined, ...]`. Add `return` before `fetch(...)` inside the map callback.\n</thought>\nconst userIds = [1, 2, 3, 4, 5];\nPromise.all(userIds.map(id => {\n  return fetch(`/api/ratings/${id}`).then(r => r.json());\n})).then(results => {\n  console.log(results);\n}).catch(err => console.error(err));"
    },
    {
        "user": "function getReviews(postId) {\n  fetch(`/api/subscriptions/${postId}`)\n    .then(res => res.json())\n    .then(paymentData => {\n      console.log(paymentData);\n    })\n    .catch(err => console.error(err));\n}",
        "assistant": "<thought>\nThe function 'getReviews' performs a fetch but does not return the resulting Promise. Any caller using `getReviews(postId).then(...)` or `await getReviews(...)` will receive `undefined` instead of the resolved value. The fix is to add `return` before the fetch call, and also return the value inside the inner `.then()` so it propagates through the chain.\n</thought>\nfunction getReviews(postId) {\n  return fetch(`/api/subscriptions/${postId}`)\n    .then(res => res.json())\n    .then(paymentData => {\n      console.log(paymentData);\n      return paymentData;\n    })\n    .catch(err => console.error(err));\n}"
    },
    {
        "user": "fetch('/api/reports')\n  .then(res => {\n    res.json();\n  })\n  .then(reportData => {\n    console.log(reportData);\n  })\n  .catch(err => console.error(err));",
        "assistant": "<thought>\nThe first `.then()` callback calls `res.json()` but does not return it. `res.json()` itself returns a Promise \u2014 by not returning it, the chain receives `undefined` in the next `.then()` instead of the parsed JSON. Always `return` Promises from intermediate `.then()` callbacks so the chain waits for them to resolve.\n</thought>\nfetch('/api/reports')\n  .then(res => {\n    return res.json();\n  })\n  .then(reportData => {\n    console.log(reportData);\n  })\n  .catch(err => console.error(err));"
    },
    {
        "user": "fetch('/api/reviews')\n  .then(res => res.json())\n  .catch(err => console.error('Error:', err))\n  .then(notifData => {\n    updateUI(notifData);\n  });",
        "assistant": "<thought>\nPlacing `.catch()` before the final `.then()` means the `.then()` runs even when an error occurs \u2014 `.catch()` handles the rejection and returns a resolved Promise (with `undefined`), and the subsequent `.then()` receives that `undefined`. `updateUI(undefined)` is almost certainly a bug. Move `.catch()` to the end so it only fires on genuine errors and doesn't allow the success handler to run on failed requests.\n</thought>\nfetch('/api/reviews')\n  .then(res => res.json())\n  .then(notifData => {\n    updateUI(notifData);\n  })\n  .catch(err => console.error('Error:', err));"
    },
    {
        "user": "function loadProduct() {\n  fetch('/api/friends')\n    .then(res => res.json())\n    .then(commentData => {\n      return commentData;\n    })\n    .catch(err => console.error(err));\n}\n\nloadProduct().then(data => console.log(data));",
        "assistant": "<thought>\n`loadProduct()` does not return the Promise it creates. The caller calls `loadProduct().then(...)`, but since `loadProduct` returns `undefined`, this throws `TypeError: Cannot read properties of undefined (reading 'then')`. The fix is simple: add `return` before `fetch(...)` so the function returns the Promise chain to its caller.\n</thought>\nfunction loadProduct() {\n  return fetch('/api/friends')\n    .then(res => res.json())\n    .then(commentData => {\n      return commentData;\n    })\n    .catch(err => console.error(err));\n}\n\nloadProduct().then(data => console.log(data));"
    },
    {
        "user": "fetch('/api/auth/login')\n  .then(res => {\n    res.json();\n  })\n  .then(teamData => {\n    console.log(teamData);\n  })\n  .catch(err => console.error(err));",
        "assistant": "<thought>\nThe first `.then()` callback calls `res.json()` but does not return it. `res.json()` itself returns a Promise \u2014 by not returning it, the chain receives `undefined` in the next `.then()` instead of the parsed JSON. Always `return` Promises from intermediate `.then()` callbacks so the chain waits for them to resolve.\n</thought>\nfetch('/api/auth/login')\n  .then(res => {\n    return res.json();\n  })\n  .then(teamData => {\n    console.log(teamData);\n  })\n  .catch(err => console.error(err));"
    },
    {
        "user": "function updateProfile() {\n  return new Promise((resolve, reject) => {\n    fetch('/api/notifications')\n      .then(res => res.json())\n      .then(data => resolve(data))\n      .catch(err => reject(err));\n  });\n}",
        "assistant": "<thought>\nThis is the 'explicit Promise constructor anti-pattern'. `fetch()` already returns a Promise \u2014 wrapping it in `new Promise(...)` adds unnecessary boilerplate and introduces risk: if the inner `.then()` throws before calling `resolve`, the outer Promise may hang forever. Simply return the existing Promise chain directly.\n</thought>\nfunction updateProfile() {\n  return fetch('/api/notifications').then(res => res.json());\n}"
    },
    {
        "user": "function loadFeed() {\n  return new Promise((resolve, reject) => {\n    fetch('/api/products')\n      .then(res => res.json())\n      .then(data => resolve(data))\n      .catch(err => reject(err));\n  });\n}",
        "assistant": "<thought>\nThis is the 'explicit Promise constructor anti-pattern'. `fetch()` already returns a Promise \u2014 wrapping it in `new Promise(...)` adds unnecessary boilerplate and introduces risk: if the inner `.then()` throws before calling `resolve`, the outer Promise may hang forever. Simply return the existing Promise chain directly.\n</thought>\nfunction loadFeed() {\n  return fetch('/api/products').then(res => res.json());\n}"
    },
    {
        "user": "const p = new Promise((resolve, reject) => {\n  const task = { id: 1, name: 'Test' };\n  resolve(task);\n  reject(new Error('Already resolved'));\n});",
        "assistant": "<thought>\nA Promise can only settle once \u2014 the first call to `resolve` or `reject` wins, and all subsequent calls are silently ignored by the spec. Calling `reject` after `resolve` does nothing, but it is misleading and indicates the developer misunderstands Promise lifecycle. The dead `reject` call should be removed.\n</thought>\nconst p = new Promise((resolve, reject) => {\n  const task = { id: 1, name: 'Test' };\n  resolve(task);\n  // Once resolved, subsequent calls to reject() or resolve() are ignored by the spec,\n  // but leaving dead code here is confusing. Remove it.\n});"
    },
    {
        "user": "fetch('/api/subscriptions')\n  .then(res => res.json())\n  .then(teamData => {\n    console.log(teamData);\n  });",
        "assistant": "<thought>\nThis Promise chain has no .catch() handler. If the network request fails or res.json() throws (e.g., non-JSON response), the rejection is silently swallowed \u2014 a hidden bug that is hard to trace. Always terminate fetch chains with .catch().\n</thought>\nfetch('/api/subscriptions')\n  .then(res => res.json())\n  .then(teamData => {\n    console.log(teamData);\n  })\n  .catch(err => console.error('Request failed:', err));"
    },
    {
        "user": "fetch('/api/users')\n  .then(res => {\n    res.json();\n  })\n  .then(teamData => {\n    console.log(teamData);\n  })\n  .catch(err => console.error(err));",
        "assistant": "<thought>\nThe first `.then()` callback calls `res.json()` but does not return it. `res.json()` itself returns a Promise \u2014 by not returning it, the chain receives `undefined` in the next `.then()` instead of the parsed JSON. Always `return` Promises from intermediate `.then()` callbacks so the chain waits for them to resolve.\n</thought>\nfetch('/api/users')\n  .then(res => {\n    return res.json();\n  })\n  .then(teamData => {\n    console.log(teamData);\n  })\n  .catch(err => console.error(err));"
    },
    {
        "user": "Promise.race([\n  fetch('/api/projects').then(r => r.json()),\n  new Promise((_, reject) => setTimeout(() => reject(new Error('Timeout')), 5000))\n]).then(data => {\n  console.log(data);\n});",
        "assistant": "<thought>\n`Promise.race()` settles with whichever Promise settles first \u2014 if that's the timeout rejection, the race rejects. Without `.catch()`, this becomes an unhandled Promise rejection. Always add `.catch()` to `Promise.race()` since the reject branch is often intentional (e.g., timeout) and must be handled explicitly.\n</thought>\nPromise.race([\n  fetch('/api/projects').then(r => r.json()),\n  new Promise((_, reject) => setTimeout(() => reject(new Error('Timeout')), 5000))\n]).then(data => {\n  console.log(data);\n}).catch(err => console.error('Race failed:', err));"
    },
    {
        "user": "fetch('/api/projects')\n  .then(res => res.json())\n  .then(teamData => {\n    render(teamData);\n  })\n  .catch(err => console.error(err));",
        "assistant": "<thought>\n`fetch()` only rejects on network-level failures (no connection, DNS failure, etc.). HTTP error responses like 404 or 500 resolve successfully! Without checking `res.ok`, a 404 response would still call `res.json()` (which may return an error object) and pass it to `render()`. Always check `res.ok` and throw manually for HTTP errors so `.catch()` handles them correctly.\n</thought>\nfetch('/api/projects')\n  .then(res => {\n    if (!res.ok) throw new Error(`HTTP error: ${res.status}`);\n    return res.json();\n  })\n  .then(teamData => {\n    render(teamData);\n  })\n  .catch(err => console.error(err));"
    },
    {
        "user": "fetch('/api/categories')\n  .then(res => res.json())\n  .then(feedData => {\n    render(feedData);\n  })\n  .catch(err => console.error(err));",
        "assistant": "<thought>\n`fetch()` only rejects on network-level failures (no connection, DNS failure, etc.). HTTP error responses like 404 or 500 resolve successfully! Without checking `res.ok`, a 404 response would still call `res.json()` (which may return an error object) and pass it to `render()`. Always check `res.ok` and throw manually for HTTP errors so `.catch()` handles them correctly.\n</thought>\nfetch('/api/categories')\n  .then(res => {\n    if (!res.ok) throw new Error(`HTTP error: ${res.status}`);\n    return res.json();\n  })\n  .then(feedData => {\n    render(feedData);\n  })\n  .catch(err => console.error(err));"
    },
    {
        "user": "function getOrder(postId) {\n  fetch(`/api/followers/${postId}`)\n    .then(res => res.json())\n    .then(itemData => {\n      console.log(itemData);\n    })\n    .catch(err => console.error(err));\n}",
        "assistant": "<thought>\nThe function 'getOrder' performs a fetch but does not return the resulting Promise. Any caller using `getOrder(postId).then(...)` or `await getOrder(...)` will receive `undefined` instead of the resolved value. The fix is to add `return` before the fetch call, and also return the value inside the inner `.then()` so it propagates through the chain.\n</thought>\nfunction getOrder(postId) {\n  return fetch(`/api/followers/${postId}`)\n    .then(res => res.json())\n    .then(itemData => {\n      console.log(itemData);\n      return itemData;\n    })\n    .catch(err => console.error(err));\n}"
    },
    {
        "user": "fetch('/api/teams')\n  .then(res => res.json())\n  .then(postData => {\n    const transformed = { ...postData, fetched: true };\n  })\n  .then(result => {\n    console.log(result); // undefined!\n  })\n  .catch(err => console.error(err));",
        "assistant": "<thought>\nThe second `.then()` uses a block-body arrow function (`=> { ... }`). Unlike concise arrow functions (`=> expression`), block bodies require an explicit `return` statement. Without it, the callback implicitly returns `undefined`, so the next `.then()` receives `undefined` instead of the `transformed` object. Add `return transformed;` before closing the block.\n</thought>\nfetch('/api/teams')\n  .then(res => res.json())\n  .then(postData => {\n    const transformed = { ...postData, fetched: true };\n    return transformed;\n  })\n  .then(result => {\n    console.log(result);\n  })\n  .catch(err => console.error(err));"
    },
    {
        "user": "fetch('/api/messages')\n  .then(res => res.json())\n  .then(product => {\n    fetch(`/api/notifications/${product.id}`)\n      .then(res2 => res2.json())\n      .then(notif => {\n        console.log(notif);\n      });\n  })\n  .catch(err => console.error(err));",
        "assistant": "<thought>\nThis is the classic 'Promise nesting' anti-pattern (sometimes called 'Promise hell'). The inner `fetch` is not returned from the outer `.then()`, so the outer chain does not wait for it \u2014 the `.catch()` won't catch errors from the inner fetch, and the chain's resolved value is `undefined`. Flatten by returning the inner fetch and continuing with chained `.then()` calls at the top level.\n</thought>\nfetch('/api/messages')\n  .then(res => res.json())\n  .then(product => {\n    return fetch(`/api/notifications/${product.id}`);\n  })\n  .then(res2 => res2.json())\n  .then(notif => {\n    console.log(notif);\n  })\n  .catch(err => console.error(err));"
    },
    {
        "user": "fetch('/api/auth/login')\n  .then(res => res.json())\n  .then(taskData => {\n    const transformed = { ...taskData, fetched: true };\n  })\n  .then(result => {\n    console.log(result); // undefined!\n  })\n  .catch(err => console.error(err));",
        "assistant": "<thought>\nThe second `.then()` uses a block-body arrow function (`=> { ... }`). Unlike concise arrow functions (`=> expression`), block bodies require an explicit `return` statement. Without it, the callback implicitly returns `undefined`, so the next `.then()` receives `undefined` instead of the `transformed` object. Add `return transformed;` before closing the block.\n</thought>\nfetch('/api/auth/login')\n  .then(res => res.json())\n  .then(taskData => {\n    const transformed = { ...taskData, fetched: true };\n    return transformed;\n  })\n  .then(result => {\n    console.log(result);\n  })\n  .catch(err => console.error(err));"
    },
    {
        "user": "const p = new Promise((resolve, reject) => {\n  const notif = { id: 1, name: 'Test' };\n  resolve(notif);\n  reject(new Error('Already resolved'));\n});",
        "assistant": "<thought>\nA Promise can only settle once \u2014 the first call to `resolve` or `reject` wins, and all subsequent calls are silently ignored by the spec. Calling `reject` after `resolve` does nothing, but it is misleading and indicates the developer misunderstands Promise lifecycle. The dead `reject` call should be removed.\n</thought>\nconst p = new Promise((resolve, reject) => {\n  const notif = { id: 1, name: 'Test' };\n  resolve(notif);\n  // Once resolved, subsequent calls to reject() or resolve() are ignored by the spec,\n  // but leaving dead code here is confusing. Remove it.\n});"
    },
    {
        "user": "fetch('/api/ratings')\n  .then(res => res.json())\n  .then(orderData => {\n    console.log(orderData);\n  });",
        "assistant": "<thought>\nThis Promise chain has no .catch() handler. If the network request fails or res.json() throws (e.g., non-JSON response), the rejection is silently swallowed \u2014 a hidden bug that is hard to trace. Always terminate fetch chains with .catch().\n</thought>\nfetch('/api/ratings')\n  .then(res => res.json())\n  .then(orderData => {\n    console.log(orderData);\n  })\n  .catch(err => console.error('Request failed:', err));"
    },
    {
        "user": "fetch('/api/ratings')\n  .then(res => res.json())\n  .then(invoiceData => {\n    render(invoiceData);\n  })\n  .catch(err => console.error(err));",
        "assistant": "<thought>\n`fetch()` only rejects on network-level failures (no connection, DNS failure, etc.). HTTP error responses like 404 or 500 resolve successfully! Without checking `res.ok`, a 404 response would still call `res.json()` (which may return an error object) and pass it to `render()`. Always check `res.ok` and throw manually for HTTP errors so `.catch()` handles them correctly.\n</thought>\nfetch('/api/ratings')\n  .then(res => {\n    if (!res.ok) throw new Error(`HTTP error: ${res.status}`);\n    return res.json();\n  })\n  .then(invoiceData => {\n    render(invoiceData);\n  })\n  .catch(err => console.error(err));"
    },
    {
        "user": "function fetchUser() {\n  return new Promise((resolve, reject) => {\n    fetch('/api/search')\n      .then(res => res.json())\n      .then(data => resolve(data))\n      .catch(err => reject(err));\n  });\n}",
        "assistant": "<thought>\nThis is the 'explicit Promise constructor anti-pattern'. `fetch()` already returns a Promise \u2014 wrapping it in `new Promise(...)` adds unnecessary boilerplate and introduces risk: if the inner `.then()` throws before calling `resolve`, the outer Promise may hang forever. Simply return the existing Promise chain directly.\n</thought>\nfunction fetchUser() {\n  return fetch('/api/search').then(res => res.json());\n}"
    },
    {
        "user": "const p = new Promise((resolve, reject) => {\n  const payment = { id: 1, name: 'Test' };\n  resolve(payment);\n  reject(new Error('Already resolved'));\n});",
        "assistant": "<thought>\nA Promise can only settle once \u2014 the first call to `resolve` or `reject` wins, and all subsequent calls are silently ignored by the spec. Calling `reject` after `resolve` does nothing, but it is misleading and indicates the developer misunderstands Promise lifecycle. The dead `reject` call should be removed.\n</thought>\nconst p = new Promise((resolve, reject) => {\n  const payment = { id: 1, name: 'Test' };\n  resolve(payment);\n  // Once resolved, subsequent calls to reject() or resolve() are ignored by the spec,\n  // but leaving dead code here is confusing. Remove it.\n});"
    },
    {
        "user": "const taskIds = [1, 2, 3, 4, 5];\nPromise.all(taskIds.map(id => {\n  fetch(`/api/cart/${id}`).then(r => r.json());\n})).then(results => {\n  console.log(results);\n}).catch(err => console.error(err));",
        "assistant": "<thought>\nThe `.map()` callback uses a block body but doesn't `return` the fetch Promise. Each callback implicitly returns `undefined`, so `Promise.all` receives an array of `undefined` values and resolves immediately without waiting for any fetch to complete. `results` will be `[undefined, undefined, undefined, ...]`. Add `return` before `fetch(...)` inside the map callback.\n</thought>\nconst taskIds = [1, 2, 3, 4, 5];\nPromise.all(taskIds.map(id => {\n  return fetch(`/api/cart/${id}`).then(r => r.json());\n})).then(results => {\n  console.log(results);\n}).catch(err => console.error(err));"
    },
    {
        "user": "fetch('/api/subscriptions')\n  .then(res => res.json())\n  .then(message => {\n    if (message.needsMore) {\n      fetch('/api/analytics').then(r => r.json()); // forgot return\n    }\n    return message;\n  })\n  .then(result => console.log(result))\n  .catch(err => console.error(err));",
        "assistant": "<thought>\nIn the conditional branch, `fetch('/api/analytics')` is called but not returned. The `.then()` callback returns `undefined` from that branch (falling through without a value), and the chain continues before the second fetch resolves. The outer `.catch()` also won't catch errors from the inner fetch. Add `return` before the conditional `fetch(...)` so the chain waits for it.\n</thought>\nfetch('/api/subscriptions')\n  .then(res => res.json())\n  .then(message => {\n    if (message.needsMore) {\n      return fetch('/api/analytics').then(r => r.json());\n    }\n    return message;\n  })\n  .then(result => console.log(result))\n  .catch(err => console.error(err));"
    },
    {
        "user": "function fetchReport() {\n  return new Promise((resolve, reject) => {\n    fetch('/api/followers')\n      .then(res => res.json())\n      .then(data => resolve(data))\n      .catch(err => reject(err));\n  });\n}",
        "assistant": "<thought>\nThis is the 'explicit Promise constructor anti-pattern'. `fetch()` already returns a Promise \u2014 wrapping it in `new Promise(...)` adds unnecessary boilerplate and introduces risk: if the inner `.then()` throws before calling `resolve`, the outer Promise may hang forever. Simply return the existing Promise chain directly.\n</thought>\nfunction fetchReport() {\n  return fetch('/api/followers').then(res => res.json());\n}"
    },
    {
        "user": "fetch('/api/posts')\n  .then(res => res.json())\n  .then(settingsData => {\n    console.log(settingsData);\n  });",
        "assistant": "<thought>\nThis Promise chain has no .catch() handler. If the network request fails or res.json() throws (e.g., non-JSON response), the rejection is silently swallowed \u2014 a hidden bug that is hard to trace. Always terminate fetch chains with .catch().\n</thought>\nfetch('/api/posts')\n  .then(res => res.json())\n  .then(settingsData => {\n    console.log(settingsData);\n  })\n  .catch(err => console.error('Request failed:', err));"
    },
    {
        "user": "const p = new Promise((resolve, reject) => {\n  const invoice = { id: 1, name: 'Test' };\n  resolve(invoice);\n  reject(new Error('Already resolved'));\n});",
        "assistant": "<thought>\nA Promise can only settle once \u2014 the first call to `resolve` or `reject` wins, and all subsequent calls are silently ignored by the spec. Calling `reject` after `resolve` does nothing, but it is misleading and indicates the developer misunderstands Promise lifecycle. The dead `reject` call should be removed.\n</thought>\nconst p = new Promise((resolve, reject) => {\n  const invoice = { id: 1, name: 'Test' };\n  resolve(invoice);\n  // Once resolved, subsequent calls to reject() or resolve() are ignored by the spec,\n  // but leaving dead code here is confusing. Remove it.\n});"
    },
    {
        "user": "function loadProduct(productId) {\n  fetch(`/api/teams/${productId}`)\n    .then(res => res.json())\n    .then(settingsData => {\n      console.log(settingsData);\n    })\n    .catch(err => console.error(err));\n}",
        "assistant": "<thought>\nThe function 'loadProduct' performs a fetch but does not return the resulting Promise. Any caller using `loadProduct(productId).then(...)` or `await loadProduct(...)` will receive `undefined` instead of the resolved value. The fix is to add `return` before the fetch call, and also return the value inside the inner `.then()` so it propagates through the chain.\n</thought>\nfunction loadProduct(productId) {\n  return fetch(`/api/teams/${productId}`)\n    .then(res => res.json())\n    .then(settingsData => {\n      console.log(settingsData);\n      return settingsData;\n    })\n    .catch(err => console.error(err));\n}"
    },
    {
        "user": "function getOrder(postId) {\n  const p = fetch(`/api/teams/${postId}`).then(res => res.json());\n  // p is never returned or used\n}",
        "assistant": "<thought>\nThe Promise is assigned to `p` but never returned or consumed. This is a 'floating Promise' \u2014 the fetch runs fire-and-forget with no way for callers to know when it completes, whether it succeeded, or to handle errors. Return the Promise from the function and add proper error handling.\n</thought>\nfunction getOrder(postId) {\n  return fetch(`/api/teams/${postId}`)\n    .then(res => res.json())\n    .catch(err => {\n      console.error('Failed to fetch:', err);\n      throw err;\n    });\n}"
    },
    {
        "user": "fetch('/api/profile')\n  .then(res => res.json())\n  .then(paymentData => {\n    console.log(paymentData);\n  });",
        "assistant": "<thought>\nThis Promise chain has no .catch() handler. If the network request fails or res.json() throws (e.g., non-JSON response), the rejection is silently swallowed \u2014 a hidden bug that is hard to trace. Always terminate fetch chains with .catch().\n</thought>\nfetch('/api/profile')\n  .then(res => res.json())\n  .then(paymentData => {\n    console.log(paymentData);\n  })\n  .catch(err => console.error('Request failed:', err));"
    },

    # ... paste 59 more examples here ...
]

# Save to file
filename = 'batch_3.json' # Change to batch_2.json for Cell 2, etc.
with open(filename, 'w') as f:
    json.dump(new_async_puzzles, f)

print(f"✅ Saved {len(new_async_puzzles)} examples to {filename}")
