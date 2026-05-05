# CELL 1 (Repeat for Cells 2-50, changing batch number)
import json

# PASTE YOUR 60 EXAMPLES HERE
# Example format:
new_async_puzzles = [
    {
        "user": "function submitForm(commentId) {\n  fetch(`/api/posts/${commentId}`)\n    .then(res => res.json())\n    .then(itemData => {\n      console.log(itemData);\n    })\n    .catch(err => console.error(err));\n}",
        "assistant": "<thought>\nThe function 'submitForm' performs a fetch but does not return the resulting Promise. Any caller using `submitForm(commentId).then(...)` or `await submitForm(...)` will receive `undefined` instead of the resolved value. The fix is to add `return` before the fetch call, and also return the value inside the inner `.then()` so it propagates through the chain.\n</thought>\nfunction submitForm(commentId) {\n  return fetch(`/api/posts/${commentId}`)\n    .then(res => res.json())\n    .then(itemData => {\n      console.log(itemData);\n      return itemData;\n    })\n    .catch(err => console.error(err));\n}"
    },
    {
        "user": "fetch('/api/payments')\n  .then(res => {\n    res.json();\n  })\n  .then(reviewData => {\n    console.log(reviewData);\n  })\n  .catch(err => console.error(err));",
        "assistant": "<thought>\nThe first `.then()` callback calls `res.json()` but does not return it. `res.json()` itself returns a Promise \u2014 by not returning it, the chain receives `undefined` in the next `.then()` instead of the parsed JSON. Always `return` Promises from intermediate `.then()` callbacks so the chain waits for them to resolve.\n</thought>\nfetch('/api/payments')\n  .then(res => {\n    return res.json();\n  })\n  .then(reviewData => {\n    console.log(reviewData);\n  })\n  .catch(err => console.error(err));"
    },
    {
        "user": "fetch('/api/checkout')\n  .then(res => res.json())\n  .then(cartData => {\n    const transformed = { ...cartData, fetched: true };\n  })\n  .then(result => {\n    console.log(result); // undefined!\n  })\n  .catch(err => console.error(err));",
        "assistant": "<thought>\nThe second `.then()` uses a block-body arrow function (`=> { ... }`). Unlike concise arrow functions (`=> expression`), block bodies require an explicit `return` statement. Without it, the callback implicitly returns `undefined`, so the next `.then()` receives `undefined` instead of the `transformed` object. Add `return transformed;` before closing the block.\n</thought>\nfetch('/api/checkout')\n  .then(res => res.json())\n  .then(cartData => {\n    const transformed = { ...cartData, fetched: true };\n    return transformed;\n  })\n  .then(result => {\n    console.log(result);\n  })\n  .catch(err => console.error(err));"
    },
    {
        "user": "Promise.all([\n  fetch('/api/products').then(r => r.json()),\n  fetch('/api/roles').then(r => r.json())\n]).then(([invoice, cart]) => {\n  console.log(invoice, cart);\n});",
        "assistant": "<thought>\n`Promise.all()` rejects immediately if any of the input Promises rejects (fail-fast behaviour). Without a `.catch()`, a single network failure causes an unhandled rejection that crashes silently in older environments or throws an UnhandledPromiseRejection warning in Node.js. Always attach `.catch()` to `Promise.all()` chains.\n</thought>\nPromise.all([\n  fetch('/api/products').then(r => r.json()),\n  fetch('/api/roles').then(r => r.json())\n]).then(([invoice, cart]) => {\n  console.log(invoice, cart);\n}).catch(err => console.error('One or more requests failed:', err));"
    },
    {
        "user": "function loadFeed() {\n  return new Promise((resolve, reject) => {\n    fetch('/api/subscriptions')\n      .then(res => res.json())\n      .then(data => resolve(data))\n      .catch(err => reject(err));\n  });\n}",
        "assistant": "<thought>\nThis is the 'explicit Promise constructor anti-pattern'. `fetch()` already returns a Promise \u2014 wrapping it in `new Promise(...)` adds unnecessary boilerplate and introduces risk: if the inner `.then()` throws before calling `resolve`, the outer Promise may hang forever. Simply return the existing Promise chain directly.\n</thought>\nfunction loadFeed() {\n  return fetch('/api/subscriptions').then(res => res.json());\n}"
    },
    {
        "user": "fetch('/api/tags')\n  .then(res => {\n    res.json();\n  })\n  .then(reportData => {\n    console.log(reportData);\n  })\n  .catch(err => console.error(err));",
        "assistant": "<thought>\nThe first `.then()` callback calls `res.json()` but does not return it. `res.json()` itself returns a Promise \u2014 by not returning it, the chain receives `undefined` in the next `.then()` instead of the parsed JSON. Always `return` Promises from intermediate `.then()` callbacks so the chain waits for them to resolve.\n</thought>\nfetch('/api/tags')\n  .then(res => {\n    return res.json();\n  })\n  .then(reportData => {\n    console.log(reportData);\n  })\n  .catch(err => console.error(err));"
    },
    {
        "user": "fetch('/api/teams')\n  .then(res => res.json())\n  .then(feed => {\n    fetch(`/api/payments/${feed.id}`)\n      .then(res2 => res2.json())\n      .then(invoice => {\n        console.log(invoice);\n      });\n  })\n  .catch(err => console.error(err));",
        "assistant": "<thought>\nThis is the classic 'Promise nesting' anti-pattern (sometimes called 'Promise hell'). The inner `fetch` is not returned from the outer `.then()`, so the outer chain does not wait for it \u2014 the `.catch()` won't catch errors from the inner fetch, and the chain's resolved value is `undefined`. Flatten by returning the inner fetch and continuing with chained `.then()` calls at the top level.\n</thought>\nfetch('/api/teams')\n  .then(res => res.json())\n  .then(feed => {\n    return fetch(`/api/payments/${feed.id}`);\n  })\n  .then(res2 => res2.json())\n  .then(invoice => {\n    console.log(invoice);\n  })\n  .catch(err => console.error(err));"
    },
    {
        "user": "fetch('/api/checkout')\n  .then(res => {\n    res.json();\n  })\n  .then(invoiceData => {\n    console.log(invoiceData);\n  })\n  .catch(err => console.error(err));",
        "assistant": "<thought>\nThe first `.then()` callback calls `res.json()` but does not return it. `res.json()` itself returns a Promise \u2014 by not returning it, the chain receives `undefined` in the next `.then()` instead of the parsed JSON. Always `return` Promises from intermediate `.then()` callbacks so the chain waits for them to resolve.\n</thought>\nfetch('/api/checkout')\n  .then(res => {\n    return res.json();\n  })\n  .then(invoiceData => {\n    console.log(invoiceData);\n  })\n  .catch(err => console.error(err));"
    },
    {
        "user": "fetch('/api/reports')\n  .then(res => res.json())\n  .then(messageData => {\n    setTimeout(() => {\n      throw new Error('Processing failed');\n    }, 100);\n  })\n  .catch(err => console.error('Caught:', err));",
        "assistant": "<thought>\nThrowing inside an asynchronous callback like `setTimeout` is not caught by the Promise chain's `.catch()`. The throw escapes the Promise context entirely and becomes an uncaught exception. To propagate async errors through the chain, wrap the async work in a `new Promise` and call `reject()` when something goes wrong.\n</thought>\nfetch('/api/reports')\n  .then(res => res.json())\n  .then(messageData => {\n    return new Promise((resolve, reject) => {\n      setTimeout(() => {\n        try {\n          // do processing\n          resolve();\n        } catch (e) {\n          reject(e);\n        }\n      }, 100);\n    });\n  })\n  .catch(err => console.error('Caught:', err));"
    },
    {
        "user": "fetch('/api/settings')\n  .then(res => res.json())\n  .then(reviewData => {\n    console.log(reviewData);\n  });",
        "assistant": "<thought>\nThis Promise chain has no .catch() handler. If the network request fails or res.json() throws (e.g., non-JSON response), the rejection is silently swallowed \u2014 a hidden bug that is hard to trace. Always terminate fetch chains with .catch().\n</thought>\nfetch('/api/settings')\n  .then(res => res.json())\n  .then(reviewData => {\n    console.log(reviewData);\n  })\n  .catch(err => console.error('Request failed:', err));"
    },
    {
        "user": "function submitForm(postId) {\n  fetch(`/api/orders/${postId}`)\n    .then(res => res.json())\n    .then(teamData => {\n      console.log(teamData);\n    })\n    .catch(err => console.error(err));\n}",
        "assistant": "<thought>\nThe function 'submitForm' performs a fetch but does not return the resulting Promise. Any caller using `submitForm(postId).then(...)` or `await submitForm(...)` will receive `undefined` instead of the resolved value. The fix is to add `return` before the fetch call, and also return the value inside the inner `.then()` so it propagates through the chain.\n</thought>\nfunction submitForm(postId) {\n  return fetch(`/api/orders/${postId}`)\n    .then(res => res.json())\n    .then(teamData => {\n      console.log(teamData);\n      return teamData;\n    })\n    .catch(err => console.error(err));\n}"
    },
    {
        "user": "function sendMessage() {\n  return new Promise((resolve, reject) => {\n    fetch('/api/followers')\n      .then(res => res.json())\n      .then(data => resolve(data))\n      .catch(err => reject(err));\n  });\n}",
        "assistant": "<thought>\nThis is the 'explicit Promise constructor anti-pattern'. `fetch()` already returns a Promise \u2014 wrapping it in `new Promise(...)` adds unnecessary boilerplate and introduces risk: if the inner `.then()` throws before calling `resolve`, the outer Promise may hang forever. Simply return the existing Promise chain directly.\n</thought>\nfunction sendMessage() {\n  return fetch('/api/followers').then(res => res.json());\n}"
    },
    {
        "user": "fetch('/api/analytics')\n  .then(res => res.json())\n  .catch(err => console.error('Error:', err))\n  .then(invoiceData => {\n    updateUI(invoiceData);\n  });",
        "assistant": "<thought>\nPlacing `.catch()` before the final `.then()` means the `.then()` runs even when an error occurs \u2014 `.catch()` handles the rejection and returns a resolved Promise (with `undefined`), and the subsequent `.then()` receives that `undefined`. `updateUI(undefined)` is almost certainly a bug. Move `.catch()` to the end so it only fires on genuine errors and doesn't allow the success handler to run on failed requests.\n</thought>\nfetch('/api/analytics')\n  .then(res => res.json())\n  .then(invoiceData => {\n    updateUI(invoiceData);\n  })\n  .catch(err => console.error('Error:', err));"
    },
    {
        "user": "function deleteItem(orderId) {\n  fetch(`/api/dashboard/${orderId}`)\n    .then(res => res.json())\n    .then(cartData => {\n      console.log(cartData);\n    })\n    .catch(err => console.error(err));\n}",
        "assistant": "<thought>\nThe function 'deleteItem' performs a fetch but does not return the resulting Promise. Any caller using `deleteItem(orderId).then(...)` or `await deleteItem(...)` will receive `undefined` instead of the resolved value. The fix is to add `return` before the fetch call, and also return the value inside the inner `.then()` so it propagates through the chain.\n</thought>\nfunction deleteItem(orderId) {\n  return fetch(`/api/dashboard/${orderId}`)\n    .then(res => res.json())\n    .then(cartData => {\n      console.log(cartData);\n      return cartData;\n    })\n    .catch(err => console.error(err));\n}"
    },
    {
        "user": "Promise.all([\n  fetch('/api/payments').then(r => r.json()),\n  fetch('/api/users').then(r => r.json())\n]).then(([review, user]) => {\n  console.log(review, user);\n});",
        "assistant": "<thought>\n`Promise.all()` rejects immediately if any of the input Promises rejects (fail-fast behaviour). Without a `.catch()`, a single network failure causes an unhandled rejection that crashes silently in older environments or throws an UnhandledPromiseRejection warning in Node.js. Always attach `.catch()` to `Promise.all()` chains.\n</thought>\nPromise.all([\n  fetch('/api/payments').then(r => r.json()),\n  fetch('/api/users').then(r => r.json())\n]).then(([review, user]) => {\n  console.log(review, user);\n}).catch(err => console.error('One or more requests failed:', err));"
    },
    {
        "user": "function sendMessage() {\n  fetch('/api/dashboard')\n    .then(res => res.json())\n    .then(userData => {\n      return userData;\n    })\n    .catch(err => console.error(err));\n}\n\nsendMessage().then(data => console.log(data));",
        "assistant": "<thought>\n`sendMessage()` does not return the Promise it creates. The caller calls `sendMessage().then(...)`, but since `sendMessage` returns `undefined`, this throws `TypeError: Cannot read properties of undefined (reading 'then')`. The fix is simple: add `return` before `fetch(...)` so the function returns the Promise chain to its caller.\n</thought>\nfunction sendMessage() {\n  return fetch('/api/dashboard')\n    .then(res => res.json())\n    .then(userData => {\n      return userData;\n    })\n    .catch(err => console.error(err));\n}\n\nsendMessage().then(data => console.log(data));"
    },
    {
        "user": "const p = new Promise((resolve, reject) => {\n  const comment = { id: 1, name: 'Test' };\n  resolve(comment);\n  reject(new Error('Already resolved'));\n});",
        "assistant": "<thought>\nA Promise can only settle once \u2014 the first call to `resolve` or `reject` wins, and all subsequent calls are silently ignored by the spec. Calling `reject` after `resolve` does nothing, but it is misleading and indicates the developer misunderstands Promise lifecycle. The dead `reject` call should be removed.\n</thought>\nconst p = new Promise((resolve, reject) => {\n  const comment = { id: 1, name: 'Test' };\n  resolve(comment);\n  // Once resolved, subsequent calls to reject() or resolve() are ignored by the spec,\n  // but leaving dead code here is confusing. Remove it.\n});"
    },
    {
        "user": "function fetchCart(teamId) {\n  const p = fetch(`/api/followers/${teamId}`).then(res => res.json());\n  // p is never returned or used\n}",
        "assistant": "<thought>\nThe Promise is assigned to `p` but never returned or consumed. This is a 'floating Promise' \u2014 the fetch runs fire-and-forget with no way for callers to know when it completes, whether it succeeded, or to handle errors. Return the Promise from the function and add proper error handling.\n</thought>\nfunction fetchCart(teamId) {\n  return fetch(`/api/followers/${teamId}`)\n    .then(res => res.json())\n    .catch(err => {\n      console.error('Failed to fetch:', err);\n      throw err;\n    });\n}"
    },
    {
        "user": "function loadSettings() {\n  return new Promise((resolve, reject) => {\n    fetch('/api/profile')\n      .then(res => res.json())\n      .then(data => resolve(data))\n      .catch(err => reject(err));\n  });\n}",
        "assistant": "<thought>\nThis is the 'explicit Promise constructor anti-pattern'. `fetch()` already returns a Promise \u2014 wrapping it in `new Promise(...)` adds unnecessary boilerplate and introduces risk: if the inner `.then()` throws before calling `resolve`, the outer Promise may hang forever. Simply return the existing Promise chain directly.\n</thought>\nfunction loadSettings() {\n  return fetch('/api/profile').then(res => res.json());\n}"
    },
    {
        "user": "fetch('/api/cart')\n  .then(res => res.json())\n  .then(report => {\n    fetch(`/api/auth/login/${report.id}`)\n      .then(res2 => res2.json())\n      .then(product => {\n        console.log(product);\n      });\n  })\n  .catch(err => console.error(err));",
        "assistant": "<thought>\nThis is the classic 'Promise nesting' anti-pattern (sometimes called 'Promise hell'). The inner `fetch` is not returned from the outer `.then()`, so the outer chain does not wait for it \u2014 the `.catch()` won't catch errors from the inner fetch, and the chain's resolved value is `undefined`. Flatten by returning the inner fetch and continuing with chained `.then()` calls at the top level.\n</thought>\nfetch('/api/cart')\n  .then(res => res.json())\n  .then(report => {\n    return fetch(`/api/auth/login/${report.id}`);\n  })\n  .then(res2 => res2.json())\n  .then(product => {\n    console.log(product);\n  })\n  .catch(err => console.error(err));"
    },
    {
        "user": "function uploadFile() {\n  return new Promise((resolve, reject) => {\n    fetch('/api/inventory')\n      .then(res => res.json())\n      .then(data => resolve(data))\n      .catch(err => reject(err));\n  });\n}",
        "assistant": "<thought>\nThis is the 'explicit Promise constructor anti-pattern'. `fetch()` already returns a Promise \u2014 wrapping it in `new Promise(...)` adds unnecessary boilerplate and introduces risk: if the inner `.then()` throws before calling `resolve`, the outer Promise may hang forever. Simply return the existing Promise chain directly.\n</thought>\nfunction uploadFile() {\n  return fetch('/api/inventory').then(res => res.json());\n}"
    },
    {
        "user": "fetch('/api/profile')\n  .then(res => res.json())\n  .then(notifData => {\n    const transformed = { ...notifData, fetched: true };\n  })\n  .then(result => {\n    console.log(result); // undefined!\n  })\n  .catch(err => console.error(err));",
        "assistant": "<thought>\nThe second `.then()` uses a block-body arrow function (`=> { ... }`). Unlike concise arrow functions (`=> expression`), block bodies require an explicit `return` statement. Without it, the callback implicitly returns `undefined`, so the next `.then()` receives `undefined` instead of the `transformed` object. Add `return transformed;` before closing the block.\n</thought>\nfetch('/api/profile')\n  .then(res => res.json())\n  .then(notifData => {\n    const transformed = { ...notifData, fetched: true };\n    return transformed;\n  })\n  .then(result => {\n    console.log(result);\n  })\n  .catch(err => console.error(err));"
    },
    {
        "user": "Promise.race([\n  fetch('/api/roles').then(r => r.json()),\n  new Promise((_, reject) => setTimeout(() => reject(new Error('Timeout')), 5000))\n]).then(data => {\n  console.log(data);\n});",
        "assistant": "<thought>\n`Promise.race()` settles with whichever Promise settles first \u2014 if that's the timeout rejection, the race rejects. Without `.catch()`, this becomes an unhandled Promise rejection. Always add `.catch()` to `Promise.race()` since the reject branch is often intentional (e.g., timeout) and must be handled explicitly.\n</thought>\nPromise.race([\n  fetch('/api/roles').then(r => r.json()),\n  new Promise((_, reject) => setTimeout(() => reject(new Error('Timeout')), 5000))\n]).then(data => {\n  console.log(data);\n}).catch(err => console.error('Race failed:', err));"
    },
    {
        "user": "const commentIds = [1, 2, 3, 4, 5];\nPromise.all(commentIds.map(id => {\n  fetch(`/api/auth/login/${id}`).then(r => r.json());\n})).then(results => {\n  console.log(results);\n}).catch(err => console.error(err));",
        "assistant": "<thought>\nThe `.map()` callback uses a block body but doesn't `return` the fetch Promise. Each callback implicitly returns `undefined`, so `Promise.all` receives an array of `undefined` values and resolves immediately without waiting for any fetch to complete. `results` will be `[undefined, undefined, undefined, ...]`. Add `return` before `fetch(...)` inside the map callback.\n</thought>\nconst commentIds = [1, 2, 3, 4, 5];\nPromise.all(commentIds.map(id => {\n  return fetch(`/api/auth/login/${id}`).then(r => r.json());\n})).then(results => {\n  console.log(results);\n}).catch(err => console.error(err));"
    },
    {
        "user": "function uploadFile() {\n  return fetch('/api/reports').then(res => res.json());\n}\n\nconst teamData = uploadFile();\nconsole.log(teamData.name); // logs undefined",
        "assistant": "<thought>\n`uploadFile()` returns a Promise, not the resolved data. Assigning the Promise to `teamData` and immediately accessing `teamData.name` reads a property on a Promise object \u2014 which is `undefined`. You must either chain `.then()` to consume the resolved value, or use `async/await` inside an `async` function.\n</thought>\nfunction uploadFile() {\n  return fetch('/api/reports').then(res => res.json());\n}\n\n// Option A: chain with .then()\nuploadFile().then(teamData => {\n  console.log(teamData.name);\n}).catch(err => console.error(err));\n\n// Option B: use async/await\nasync function run() {\n  const teamData = await uploadFile();\n  console.log(teamData.name);\n}\nrun().catch(err => console.error(err));"
    },
    {
        "user": "Promise.all([\n  fetch('/api/media/upload').then(r => r.json()),\n  fetch('/api/posts').then(r => r.json())\n]).then(([feed, team]) => {\n  console.log(feed, team);\n});",
        "assistant": "<thought>\n`Promise.all()` rejects immediately if any of the input Promises rejects (fail-fast behaviour). Without a `.catch()`, a single network failure causes an unhandled rejection that crashes silently in older environments or throws an UnhandledPromiseRejection warning in Node.js. Always attach `.catch()` to `Promise.all()` chains.\n</thought>\nPromise.all([\n  fetch('/api/media/upload').then(r => r.json()),\n  fetch('/api/posts').then(r => r.json())\n]).then(([feed, team]) => {\n  console.log(feed, team);\n}).catch(err => console.error('One or more requests failed:', err));"
    },
    {
        "user": "fetch('/api/search')\n  .then(res => res.json())\n  .catch(err => {\n    console.error(err);\n    return null;\n  })\n  .then(reviewData => {\n    console.log(reviewData.items.length); // TypeError if dv is null\n  });",
        "assistant": "<thought>\nThe `.catch()` recovers from the error by returning `null`, which converts the rejected Promise into a resolved one. The next `.then()` then receives `null` as `reviewData` and tries to access `reviewData.items.length`, causing a TypeError. Either move `.catch()` to the end (after all `.then()` handlers) or guard against `null` in the `.then()` callback.\n</thought>\nfetch('/api/search')\n  .then(res => res.json())\n  .then(reviewData => {\n    console.log(reviewData.items.length);\n  })\n  .catch(err => {\n    console.error(err);\n    // Handle the error here without passing null to success handler\n  });"
    },
    {
        "user": "const invoiceIds = [1, 2, 3, 4, 5];\nPromise.all(invoiceIds.map(id => {\n  fetch(`/api/projects/${id}`).then(r => r.json());\n})).then(results => {\n  console.log(results);\n}).catch(err => console.error(err));",
        "assistant": "<thought>\nThe `.map()` callback uses a block body but doesn't `return` the fetch Promise. Each callback implicitly returns `undefined`, so `Promise.all` receives an array of `undefined` values and resolves immediately without waiting for any fetch to complete. `results` will be `[undefined, undefined, undefined, ...]`. Add `return` before `fetch(...)` inside the map callback.\n</thought>\nconst invoiceIds = [1, 2, 3, 4, 5];\nPromise.all(invoiceIds.map(id => {\n  return fetch(`/api/projects/${id}`).then(r => r.json());\n})).then(results => {\n  console.log(results);\n}).catch(err => console.error(err));"
    },
    {
        "user": "Promise.race([\n  fetch('/api/cart').then(r => r.json()),\n  new Promise((_, reject) => setTimeout(() => reject(new Error('Timeout')), 5000))\n]).then(data => {\n  console.log(data);\n});",
        "assistant": "<thought>\n`Promise.race()` settles with whichever Promise settles first \u2014 if that's the timeout rejection, the race rejects. Without `.catch()`, this becomes an unhandled Promise rejection. Always add `.catch()` to `Promise.race()` since the reject branch is often intentional (e.g., timeout) and must be handled explicitly.\n</thought>\nPromise.race([\n  fetch('/api/cart').then(r => r.json()),\n  new Promise((_, reject) => setTimeout(() => reject(new Error('Timeout')), 5000))\n]).then(data => {\n  console.log(data);\n}).catch(err => console.error('Race failed:', err));"
    },    # ... paste 59 more examples here ...
]

# Save to file
filename = 'batch_1.json' # Change to batch_2.json for Cell 2, etc.
with open(filename, 'w') as f:
    json.dump(new_async_puzzles, f)

print(f"✅ Saved {len(new_async_puzzles)} examples to {filename}")
