# CELL 1 (Repeat for Cells 2-50, changing batch number)
import json

# PASTE YOUR 60 EXAMPLES HERE
# Example format:
new_async_puzzles = [
    {
        "user": "function sendMessage() {\n  fetch('/api/settings')\n    .then(res => res.json())\n    .then(feedData => {\n      return feedData;\n    })\n    .catch(err => console.error(err));\n}\n\nsendMessage().then(data => console.log(data));",
        "assistant": "<thought>\n`sendMessage()` does not return the Promise it creates. The caller calls `sendMessage().then(...)`, but since `sendMessage` returns `undefined`, this throws `TypeError: Cannot read properties of undefined (reading 'then')`. The fix is simple: add `return` before `fetch(...)` so the function returns the Promise chain to its caller.\n</thought>\nfunction sendMessage() {\n  return fetch('/api/settings')\n    .then(res => res.json())\n    .then(feedData => {\n      return feedData;\n    })\n    .catch(err => console.error(err));\n}\n\nsendMessage().then(data => console.log(data));"
    },
    {
        "user": "function updateProfile() {\n  return fetch('/api/followers').then(res => res.json());\n}\n\nconst reviewData = updateProfile();\nconsole.log(reviewData.name); // logs undefined",
        "assistant": "<thought>\n`updateProfile()` returns a Promise, not the resolved data. Assigning the Promise to `reviewData` and immediately accessing `reviewData.name` reads a property on a Promise object \u2014 which is `undefined`. You must either chain `.then()` to consume the resolved value, or use `async/await` inside an `async` function.\n</thought>\nfunction updateProfile() {\n  return fetch('/api/followers').then(res => res.json());\n}\n\n// Option A: chain with .then()\nupdateProfile().then(reviewData => {\n  console.log(reviewData.name);\n}).catch(err => console.error(err));\n\n// Option B: use async/await\nasync function run() {\n  const reviewData = await updateProfile();\n  console.log(reviewData.name);\n}\nrun().catch(err => console.error(err));"
    },
    {
        "user": "function loadProduct() {\n  return fetch('/api/roles')\n    .then(res => res.json())\n    .catch(err => {\n      console.error(err);\n    });\n}\n\nloadProduct().then(data => {\n  console.log(data.name);\n});",
        "assistant": "<thought>\nThe `.catch()` logs the error but does not re-throw it. This converts a rejected Promise into a resolved one (with value `undefined`). The caller's `.then()` then runs and tries to access `data.name` on `undefined`, causing a TypeError. Either re-throw the error inside `.catch()` or return a sensible default value so callers can handle failures properly.\n</thought>\nfunction loadProduct() {\n  return fetch('/api/roles')\n    .then(res => res.json())\n    .catch(err => {\n      console.error(err);\n      throw err; // re-throw so callers know the operation failed\n    });\n}\n\nloadProduct().then(data => {\n  console.log(data.name);\n}).catch(err => console.error('Caught in caller:', err));"
    },
    {
        "user": "function fetchReport() {\n  return new Promise((resolve, reject) => {\n    fetch('/api/search')\n      .then(res => res.json())\n      .then(data => resolve(data))\n      .catch(err => reject(err));\n  });\n}",
        "assistant": "<thought>\nThis is the 'explicit Promise constructor anti-pattern'. `fetch()` already returns a Promise \u2014 wrapping it in `new Promise(...)` adds unnecessary boilerplate and introduces risk: if the inner `.then()` throws before calling `resolve`, the outer Promise may hang forever. Simply return the existing Promise chain directly.\n</thought>\nfunction fetchReport() {\n  return fetch('/api/search').then(res => res.json());\n}"
    },
    {
        "user": "fetch('/api/products')\n  .then(res => {\n    res.json();\n  })\n  .then(reviewData => {\n    console.log(reviewData);\n  })\n  .catch(err => console.error(err));",
        "assistant": "<thought>\nThe first `.then()` callback calls `res.json()` but does not return it. `res.json()` itself returns a Promise \u2014 by not returning it, the chain receives `undefined` in the next `.then()` instead of the parsed JSON. Always `return` Promises from intermediate `.then()` callbacks so the chain waits for them to resolve.\n</thought>\nfetch('/api/products')\n  .then(res => {\n    return res.json();\n  })\n  .then(reviewData => {\n    console.log(reviewData);\n  })\n  .catch(err => console.error(err));"
    },
    {
        "user": "fetch('/api/cart')\n  .then(res => res.json())\n  .then(itemData => {\n    console.log(itemData);\n  });",
        "assistant": "<thought>\nThis Promise chain has no .catch() handler. If the network request fails or res.json() throws (e.g., non-JSON response), the rejection is silently swallowed \u2014 a hidden bug that is hard to trace. Always terminate fetch chains with .catch().\n</thought>\nfetch('/api/cart')\n  .then(res => res.json())\n  .then(itemData => {\n    console.log(itemData);\n  })\n  .catch(err => console.error('Request failed:', err));"
    },
    {
        "user": "fetch('/api/payments')\n  .then(res => res.json())\n  .then(item => {\n    fetch(`/api/users/${item.id}`)\n      .then(res2 => res2.json())\n      .then(review => {\n        console.log(review);\n      });\n  })\n  .catch(err => console.error(err));",
        "assistant": "<thought>\nThis is the classic 'Promise nesting' anti-pattern (sometimes called 'Promise hell'). The inner `fetch` is not returned from the outer `.then()`, so the outer chain does not wait for it \u2014 the `.catch()` won't catch errors from the inner fetch, and the chain's resolved value is `undefined`. Flatten by returning the inner fetch and continuing with chained `.then()` calls at the top level.\n</thought>\nfetch('/api/payments')\n  .then(res => res.json())\n  .then(item => {\n    return fetch(`/api/users/${item.id}`);\n  })\n  .then(res2 => res2.json())\n  .then(review => {\n    console.log(review);\n  })\n  .catch(err => console.error(err));"
    },
    {
        "user": "fetch('/api/friends')\n  .then(res => res.json())\n  .catch(err => {\n    console.error(err);\n    return null;\n  })\n  .then(feedData => {\n    console.log(feedData.items.length); // TypeError if dv is null\n  });",
        "assistant": "<thought>\nThe `.catch()` recovers from the error by returning `null`, which converts the rejected Promise into a resolved one. The next `.then()` then receives `null` as `feedData` and tries to access `feedData.items.length`, causing a TypeError. Either move `.catch()` to the end (after all `.then()` handlers) or guard against `null` in the `.then()` callback.\n</thought>\nfetch('/api/friends')\n  .then(res => res.json())\n  .then(feedData => {\n    console.log(feedData.items.length);\n  })\n  .catch(err => {\n    console.error(err);\n    // Handle the error here without passing null to success handler\n  });"
    },
    {
        "user": "fetch('/api/subscriptions')\n  .then(res => res.json())\n  .then(commentData => {\n    setTimeout(() => {\n      throw new Error('Processing failed');\n    }, 100);\n  })\n  .catch(err => console.error('Caught:', err));",
        "assistant": "<thought>\nThrowing inside an asynchronous callback like `setTimeout` is not caught by the Promise chain's `.catch()`. The throw escapes the Promise context entirely and becomes an uncaught exception. To propagate async errors through the chain, wrap the async work in a `new Promise` and call `reject()` when something goes wrong.\n</thought>\nfetch('/api/subscriptions')\n  .then(res => res.json())\n  .then(commentData => {\n    return new Promise((resolve, reject) => {\n      setTimeout(() => {\n        try {\n          // do processing\n          resolve();\n        } catch (e) {\n          reject(e);\n        }\n      }, 100);\n    });\n  })\n  .catch(err => console.error('Caught:', err));"
    },
    {
        "user": "fetch('/api/products')\n  .then(res => res.json())\n  .then(item => {\n    if (item.needsMore) {\n      fetch('/api/roles').then(r => r.json()); // forgot return\n    }\n    return item;\n  })\n  .then(result => console.log(result))\n  .catch(err => console.error(err));",
        "assistant": "<thought>\nIn the conditional branch, `fetch('/api/roles')` is called but not returned. The `.then()` callback returns `undefined` from that branch (falling through without a value), and the chain continues before the second fetch resolves. The outer `.catch()` also won't catch errors from the inner fetch. Add `return` before the conditional `fetch(...)` so the chain waits for it.\n</thought>\nfetch('/api/products')\n  .then(res => res.json())\n  .then(item => {\n    if (item.needsMore) {\n      return fetch('/api/roles').then(r => r.json());\n    }\n    return item;\n  })\n  .then(result => console.log(result))\n  .catch(err => console.error(err));"
    },
    {
        "user": "Promise.all([\n  fetch('/api/tasks').then(r => r.json()),\n  fetch('/api/teams').then(r => r.json())\n]).then(([comment, post]) => {\n  console.log(comment, post);\n});",
        "assistant": "<thought>\n`Promise.all()` rejects immediately if any of the input Promises rejects (fail-fast behaviour). Without a `.catch()`, a single network failure causes an unhandled rejection that crashes silently in older environments or throws an UnhandledPromiseRejection warning in Node.js. Always attach `.catch()` to `Promise.all()` chains.\n</thought>\nPromise.all([\n  fetch('/api/tasks').then(r => r.json()),\n  fetch('/api/teams').then(r => r.json())\n]).then(([comment, post]) => {\n  console.log(comment, post);\n}).catch(err => console.error('One or more requests failed:', err));"
    },
    {
        "user": "fetch('/api/ratings')\n  .then(res => res.json())\n  .then(message => {\n    fetch(`/api/dashboard/${message.id}`)\n      .then(res2 => res2.json())\n      .then(settings => {\n        console.log(settings);\n      });\n  })\n  .catch(err => console.error(err));",
        "assistant": "<thought>\nThis is the classic 'Promise nesting' anti-pattern (sometimes called 'Promise hell'). The inner `fetch` is not returned from the outer `.then()`, so the outer chain does not wait for it \u2014 the `.catch()` won't catch errors from the inner fetch, and the chain's resolved value is `undefined`. Flatten by returning the inner fetch and continuing with chained `.then()` calls at the top level.\n</thought>\nfetch('/api/ratings')\n  .then(res => res.json())\n  .then(message => {\n    return fetch(`/api/dashboard/${message.id}`);\n  })\n  .then(res2 => res2.json())\n  .then(settings => {\n    console.log(settings);\n  })\n  .catch(err => console.error(err));"
    },
    {
        "user": "fetch('/api/search')\n  .then(res => res.json())\n  .catch(err => {\n    console.error(err);\n    return null;\n  })\n  .then(reviewData => {\n    console.log(reviewData.items.length); // TypeError if dv is null\n  });",
        "assistant": "<thought>\nThe `.catch()` recovers from the error by returning `null`, which converts the rejected Promise into a resolved one. The next `.then()` then receives `null` as `reviewData` and tries to access `reviewData.items.length`, causing a TypeError. Either move `.catch()` to the end (after all `.then()` handlers) or guard against `null` in the `.then()` callback.\n</thought>\nfetch('/api/search')\n  .then(res => res.json())\n  .then(reviewData => {\n    console.log(reviewData.items.length);\n  })\n  .catch(err => {\n    console.error(err);\n    // Handle the error here without passing null to success handler\n  });"
    },
    {
        "user": "const teamIds = [1, 2, 3, 4, 5];\nPromise.all(teamIds.map(id => {\n  fetch(`/api/dashboard/${id}`).then(r => r.json());\n})).then(results => {\n  console.log(results);\n}).catch(err => console.error(err));",
        "assistant": "<thought>\nThe `.map()` callback uses a block body but doesn't `return` the fetch Promise. Each callback implicitly returns `undefined`, so `Promise.all` receives an array of `undefined` values and resolves immediately without waiting for any fetch to complete. `results` will be `[undefined, undefined, undefined, ...]`. Add `return` before `fetch(...)` inside the map callback.\n</thought>\nconst teamIds = [1, 2, 3, 4, 5];\nPromise.all(teamIds.map(id => {\n  return fetch(`/api/dashboard/${id}`).then(r => r.json());\n})).then(results => {\n  console.log(results);\n}).catch(err => console.error(err));"
    },
    {
        "user": "function updateProfile(userId) {\n  const p = fetch(`/api/tasks/${userId}`).then(res => res.json());\n  // p is never returned or used\n}",
        "assistant": "<thought>\nThe Promise is assigned to `p` but never returned or consumed. This is a 'floating Promise' \u2014 the fetch runs fire-and-forget with no way for callers to know when it completes, whether it succeeded, or to handle errors. Return the Promise from the function and add proper error handling.\n</thought>\nfunction updateProfile(userId) {\n  return fetch(`/api/tasks/${userId}`)\n    .then(res => res.json())\n    .catch(err => {\n      console.error('Failed to fetch:', err);\n      throw err;\n    });\n}"
    },
    {
        "user": "fetch('/api/friends')\n  .then(res => res.json())\n  .then(notifData => {\n    console.log(notifData);\n  });",
        "assistant": "<thought>\nThis Promise chain has no .catch() handler. If the network request fails or res.json() throws (e.g., non-JSON response), the rejection is silently swallowed \u2014 a hidden bug that is hard to trace. Always terminate fetch chains with .catch().\n</thought>\nfetch('/api/friends')\n  .then(res => res.json())\n  .then(notifData => {\n    console.log(notifData);\n  })\n  .catch(err => console.error('Request failed:', err));"
    },
    {
        "user": "const taskIds = [1, 2, 3, 4, 5];\nPromise.all(taskIds.map(id => {\n  fetch(`/api/invoices/${id}`).then(r => r.json());\n})).then(results => {\n  console.log(results);\n}).catch(err => console.error(err));",
        "assistant": "<thought>\nThe `.map()` callback uses a block body but doesn't `return` the fetch Promise. Each callback implicitly returns `undefined`, so `Promise.all` receives an array of `undefined` values and resolves immediately without waiting for any fetch to complete. `results` will be `[undefined, undefined, undefined, ...]`. Add `return` before `fetch(...)` inside the map callback.\n</thought>\nconst taskIds = [1, 2, 3, 4, 5];\nPromise.all(taskIds.map(id => {\n  return fetch(`/api/invoices/${id}`).then(r => r.json());\n})).then(results => {\n  console.log(results);\n}).catch(err => console.error(err));"
    }
    # ... paste 59 more examples here ...
]

# Save to file
filename = 'batch_14.json' # Change to batch_2.json for Cell 2, etc.
with open(filename, 'w') as f:
    json.dump(new_async_puzzles, f)

print(f"✅ Saved {len(new_async_puzzles)} examples to {filename}")
