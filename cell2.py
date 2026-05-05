# CELL 1 (Repeat for Cells 2-50, changing batch number)
import json

# PASTE YOUR 60 EXAMPLES HERE
# Example format:
new_async_puzzles = [
   {
        "user": "function getInvoice(commentId) {\n  fetch(`/api/payments/${commentId}`)\n    .then(res => res.json())\n    .then(settingsData => {\n      console.log(settingsData);\n    })\n    .catch(err => console.error(err));\n}",
        "assistant": "<thought>\nThe function 'getInvoice' performs a fetch but does not return the resulting Promise. Any caller using `getInvoice(commentId).then(...)` or `await getInvoice(...)` will receive `undefined` instead of the resolved value. The fix is to add `return` before the fetch call, and also return the value inside the inner `.then()` so it propagates through the chain.\n</thought>\nfunction getInvoice(commentId) {\n  return fetch(`/api/payments/${commentId}`)\n    .then(res => res.json())\n    .then(settingsData => {\n      console.log(settingsData);\n      return settingsData;\n    })\n    .catch(err => console.error(err));\n}"
    },
    {
        "user": "function getOrder() {\n  fetch('/api/analytics')\n    .then(res => res.json())\n    .then(notifData => {\n      return notifData;\n    })\n    .catch(err => console.error(err));\n}\n\ngetOrder().then(data => console.log(data));",
        "assistant": "<thought>\n`getOrder()` does not return the Promise it creates. The caller calls `getOrder().then(...)`, but since `getOrder` returns `undefined`, this throws `TypeError: Cannot read properties of undefined (reading 'then')`. The fix is simple: add `return` before `fetch(...)` so the function returns the Promise chain to its caller.\n</thought>\nfunction getOrder() {\n  return fetch('/api/analytics')\n    .then(res => res.json())\n    .then(notifData => {\n      return notifData;\n    })\n    .catch(err => console.error(err));\n}\n\ngetOrder().then(data => console.log(data));"
    },
    {
        "user": "fetch('/api/products')\n  .then(res => {\n    res.json();\n  })\n  .then(notifData => {\n    console.log(notifData);\n  })\n  .catch(err => console.error(err));",
        "assistant": "<thought>\nThe first `.then()` callback calls `res.json()` but does not return it. `res.json()` itself returns a Promise \u2014 by not returning it, the chain receives `undefined` in the next `.then()` instead of the parsed JSON. Always `return` Promises from intermediate `.then()` callbacks so the chain waits for them to resolve.\n</thought>\nfetch('/api/products')\n  .then(res => {\n    return res.json();\n  })\n  .then(notifData => {\n    console.log(notifData);\n  })\n  .catch(err => console.error(err));"
    },
    {
        "user": "function submitForm() {\n  return fetch('/api/reports').then(res => res.json());\n}\n\nconst messageData = submitForm();\nconsole.log(messageData.name); // logs undefined",
        "assistant": "<thought>\n`submitForm()` returns a Promise, not the resolved data. Assigning the Promise to `messageData` and immediately accessing `messageData.name` reads a property on a Promise object \u2014 which is `undefined`. You must either chain `.then()` to consume the resolved value, or use `async/await` inside an `async` function.\n</thought>\nfunction submitForm() {\n  return fetch('/api/reports').then(res => res.json());\n}\n\n// Option A: chain with .then()\nsubmitForm().then(messageData => {\n  console.log(messageData.name);\n}).catch(err => console.error(err));\n\n// Option B: use async/await\nasync function run() {\n  const messageData = await submitForm();\n  console.log(messageData.name);\n}\nrun().catch(err => console.error(err));"
    },
    {
        "user": "const productIds = [1, 2, 3, 4, 5];\nPromise.all(productIds.map(id => {\n  fetch(`/api/tags/${id}`).then(r => r.json());\n})).then(results => {\n  console.log(results);\n}).catch(err => console.error(err));",
        "assistant": "<thought>\nThe `.map()` callback uses a block body but doesn't `return` the fetch Promise. Each callback implicitly returns `undefined`, so `Promise.all` receives an array of `undefined` values and resolves immediately without waiting for any fetch to complete. `results` will be `[undefined, undefined, undefined, ...]`. Add `return` before `fetch(...)` inside the map callback.\n</thought>\nconst productIds = [1, 2, 3, 4, 5];\nPromise.all(productIds.map(id => {\n  return fetch(`/api/tags/${id}`).then(r => r.json());\n})).then(results => {\n  console.log(results);\n}).catch(err => console.error(err));"
    },
    {
        "user": "fetch('/api/dashboard')\n  .then(res => {\n    res.json();\n  })\n  .then(postData => {\n    console.log(postData);\n  })\n  .catch(err => console.error(err));",
        "assistant": "<thought>\nThe first `.then()` callback calls `res.json()` but does not return it. `res.json()` itself returns a Promise \u2014 by not returning it, the chain receives `undefined` in the next `.then()` instead of the parsed JSON. Always `return` Promises from intermediate `.then()` callbacks so the chain waits for them to resolve.\n</thought>\nfetch('/api/dashboard')\n  .then(res => {\n    return res.json();\n  })\n  .then(postData => {\n    console.log(postData);\n  })\n  .catch(err => console.error(err));"
    },
    {
        "user": "fetch('/api/subscriptions')\n  .then(res => res.json())\n  .then(product => {\n    fetch(`/api/analytics/${product.id}`)\n      .then(res2 => res2.json())\n      .then(team => {\n        console.log(team);\n      });\n  })\n  .catch(err => console.error(err));",
        "assistant": "<thought>\nThis is the classic 'Promise nesting' anti-pattern (sometimes called 'Promise hell'). The inner `fetch` is not returned from the outer `.then()`, so the outer chain does not wait for it \u2014 the `.catch()` won't catch errors from the inner fetch, and the chain's resolved value is `undefined`. Flatten by returning the inner fetch and continuing with chained `.then()` calls at the top level.\n</thought>\nfetch('/api/subscriptions')\n  .then(res => res.json())\n  .then(product => {\n    return fetch(`/api/analytics/${product.id}`);\n  })\n  .then(res2 => res2.json())\n  .then(team => {\n    console.log(team);\n  })\n  .catch(err => console.error(err));"
    },
    {
        "user": "fetch('/api/media/upload')\n  .then(res => res.json())\n  .catch(err => {\n    console.error(err);\n    return null;\n  })\n  .then(userData => {\n    console.log(userData.items.length); // TypeError if dv is null\n  });",
        "assistant": "<thought>\nThe `.catch()` recovers from the error by returning `null`, which converts the rejected Promise into a resolved one. The next `.then()` then receives `null` as `userData` and tries to access `userData.items.length`, causing a TypeError. Either move `.catch()` to the end (after all `.then()` handlers) or guard against `null` in the `.then()` callback.\n</thought>\nfetch('/api/media/upload')\n  .then(res => res.json())\n  .then(userData => {\n    console.log(userData.items.length);\n  })\n  .catch(err => {\n    console.error(err);\n    // Handle the error here without passing null to success handler\n  });"
    },
    {
        "user": "fetch('/api/products')\n  .then(res => res.json())\n  .then(review => {\n    fetch(`/api/roles/${review.id}`)\n      .then(res2 => res2.json())\n      .then(product => {\n        console.log(product);\n      });\n  })\n  .catch(err => console.error(err));",
        "assistant": "<thought>\nThis is the classic 'Promise nesting' anti-pattern (sometimes called 'Promise hell'). The inner `fetch` is not returned from the outer `.then()`, so the outer chain does not wait for it \u2014 the `.catch()` won't catch errors from the inner fetch, and the chain's resolved value is `undefined`. Flatten by returning the inner fetch and continuing with chained `.then()` calls at the top level.\n</thought>\nfetch('/api/products')\n  .then(res => res.json())\n  .then(review => {\n    return fetch(`/api/roles/${review.id}`);\n  })\n  .then(res2 => res2.json())\n  .then(product => {\n    console.log(product);\n  })\n  .catch(err => console.error(err));"
    },
    {
        "user": "function loadFeed(productId) {\n  fetch(`/api/users/${productId}`)\n    .then(res => res.json())\n    .then(feedData => {\n      console.log(feedData);\n    })\n    .catch(err => console.error(err));\n}",
        "assistant": "<thought>\nThe function 'loadFeed' performs a fetch but does not return the resulting Promise. Any caller using `loadFeed(productId).then(...)` or `await loadFeed(...)` will receive `undefined` instead of the resolved value. The fix is to add `return` before the fetch call, and also return the value inside the inner `.then()` so it propagates through the chain.\n</thought>\nfunction loadFeed(productId) {\n  return fetch(`/api/users/${productId}`)\n    .then(res => res.json())\n    .then(feedData => {\n      console.log(feedData);\n      return feedData;\n    })\n    .catch(err => console.error(err));\n}"
    },
    {
        "user": "const p = new Promise((resolve, reject) => {\n  const post = { id: 1, name: 'Test' };\n  resolve(post);\n  reject(new Error('Already resolved'));\n});",
        "assistant": "<thought>\nA Promise can only settle once \u2014 the first call to `resolve` or `reject` wins, and all subsequent calls are silently ignored by the spec. Calling `reject` after `resolve` does nothing, but it is misleading and indicates the developer misunderstands Promise lifecycle. The dead `reject` call should be removed.\n</thought>\nconst p = new Promise((resolve, reject) => {\n  const post = { id: 1, name: 'Test' };\n  resolve(post);\n  // Once resolved, subsequent calls to reject() or resolve() are ignored by the spec,\n  // but leaving dead code here is confusing. Remove it.\n});"
    },
    {
        "user": "function fetchUser() {\n  return fetch('/api/projects')\n    .then(res => res.json())\n    .catch(err => {\n      console.error(err);\n    });\n}\n\nfetchUser().then(data => {\n  console.log(data.name);\n});",
        "assistant": "<thought>\nThe `.catch()` logs the error but does not re-throw it. This converts a rejected Promise into a resolved one (with value `undefined`). The caller's `.then()` then runs and tries to access `data.name` on `undefined`, causing a TypeError. Either re-throw the error inside `.catch()` or return a sensible default value so callers can handle failures properly.\n</thought>\nfunction fetchUser() {\n  return fetch('/api/projects')\n    .then(res => res.json())\n    .catch(err => {\n      console.error(err);\n      throw err; // re-throw so callers know the operation failed\n    });\n}\n\nfetchUser().then(data => {\n  console.log(data.name);\n}).catch(err => console.error('Caught in caller:', err));"
    },
    {
        "user": "function sendMessage() {\n  return fetch('/api/subscriptions').then(res => res.json());\n}\n\nconst paymentData = sendMessage();\nconsole.log(paymentData.name); // logs undefined",
        "assistant": "<thought>\n`sendMessage()` returns a Promise, not the resolved data. Assigning the Promise to `paymentData` and immediately accessing `paymentData.name` reads a property on a Promise object \u2014 which is `undefined`. You must either chain `.then()` to consume the resolved value, or use `async/await` inside an `async` function.\n</thought>\nfunction sendMessage() {\n  return fetch('/api/subscriptions').then(res => res.json());\n}\n\n// Option A: chain with .then()\nsendMessage().then(paymentData => {\n  console.log(paymentData.name);\n}).catch(err => console.error(err));\n\n// Option B: use async/await\nasync function run() {\n  const paymentData = await sendMessage();\n  console.log(paymentData.name);\n}\nrun().catch(err => console.error(err));"
    },
    {
        "user": "function fetchUser(productId) {\n  fetch(`/api/roles/${productId}`)\n    .then(res => res.json())\n    .then(itemData => {\n      console.log(itemData);\n    })\n    .catch(err => console.error(err));\n}",
        "assistant": "<thought>\nThe function 'fetchUser' performs a fetch but does not return the resulting Promise. Any caller using `fetchUser(productId).then(...)` or `await fetchUser(...)` will receive `undefined` instead of the resolved value. The fix is to add `return` before the fetch call, and also return the value inside the inner `.then()` so it propagates through the chain.\n</thought>\nfunction fetchUser(productId) {\n  return fetch(`/api/roles/${productId}`)\n    .then(res => res.json())\n    .then(itemData => {\n      console.log(itemData);\n      return itemData;\n    })\n    .catch(err => console.error(err));\n}"
    },
    {
        "user": "fetch('/api/analytics')\n  .then(res => res.json())\n  .then(postData => {\n    render(postData);\n  })\n  .catch(err => console.error(err));",
        "assistant": "<thought>\n`fetch()` only rejects on network-level failures (no connection, DNS failure, etc.). HTTP error responses like 404 or 500 resolve successfully! Without checking `res.ok`, a 404 response would still call `res.json()` (which may return an error object) and pass it to `render()`. Always check `res.ok` and throw manually for HTTP errors so `.catch()` handles them correctly.\n</thought>\nfetch('/api/analytics')\n  .then(res => {\n    if (!res.ok) throw new Error(`HTTP error: ${res.status}`);\n    return res.json();\n  })\n  .then(postData => {\n    render(postData);\n  })\n  .catch(err => console.error(err));"
    },
    {
        "user": "function uploadFile() {\n  fetch('/api/profile')\n    .then(res => res.json())\n    .then(reportData => {\n      return reportData;\n    })\n    .catch(err => console.error(err));\n}\n\nuploadFile().then(data => console.log(data));",
        "assistant": "<thought>\n`uploadFile()` does not return the Promise it creates. The caller calls `uploadFile().then(...)`, but since `uploadFile` returns `undefined`, this throws `TypeError: Cannot read properties of undefined (reading 'then')`. The fix is simple: add `return` before `fetch(...)` so the function returns the Promise chain to its caller.\n</thought>\nfunction uploadFile() {\n  return fetch('/api/profile')\n    .then(res => res.json())\n    .then(reportData => {\n      return reportData;\n    })\n    .catch(err => console.error(err));\n}\n\nuploadFile().then(data => console.log(data));"
    },
    {
        "user": "const p = new Promise((resolve, reject) => {\n  const feed = { id: 1, name: 'Test' };\n  resolve(feed);\n  reject(new Error('Already resolved'));\n});",
        "assistant": "<thought>\nA Promise can only settle once \u2014 the first call to `resolve` or `reject` wins, and all subsequent calls are silently ignored by the spec. Calling `reject` after `resolve` does nothing, but it is misleading and indicates the developer misunderstands Promise lifecycle. The dead `reject` call should be removed.\n</thought>\nconst p = new Promise((resolve, reject) => {\n  const feed = { id: 1, name: 'Test' };\n  resolve(feed);\n  // Once resolved, subsequent calls to reject() or resolve() are ignored by the spec,\n  // but leaving dead code here is confusing. Remove it.\n});"
    },
    {
        "user": "function getInvoice() {\n  return new Promise((resolve, reject) => {\n    fetch('/api/roles')\n      .then(res => res.json())\n      .then(data => resolve(data))\n      .catch(err => reject(err));\n  });\n}",
        "assistant": "<thought>\nThis is the 'explicit Promise constructor anti-pattern'. `fetch()` already returns a Promise \u2014 wrapping it in `new Promise(...)` adds unnecessary boilerplate and introduces risk: if the inner `.then()` throws before calling `resolve`, the outer Promise may hang forever. Simply return the existing Promise chain directly.\n</thought>\nfunction getInvoice() {\n  return fetch('/api/roles').then(res => res.json());\n}"
    },
    {
        "user": "function sendMessage() {\n  fetch('/api/followers')\n    .then(res => res.json())\n    .then(productData => {\n      return productData;\n    })\n    .catch(err => console.error(err));\n}\n\nsendMessage().then(data => console.log(data));",
        "assistant": "<thought>\n`sendMessage()` does not return the Promise it creates. The caller calls `sendMessage().then(...)`, but since `sendMessage` returns `undefined`, this throws `TypeError: Cannot read properties of undefined (reading 'then')`. The fix is simple: add `return` before `fetch(...)` so the function returns the Promise chain to its caller.\n</thought>\nfunction sendMessage() {\n  return fetch('/api/followers')\n    .then(res => res.json())\n    .then(productData => {\n      return productData;\n    })\n    .catch(err => console.error(err));\n}\n\nsendMessage().then(data => console.log(data));"
    },
    {
        "user": "fetch('/api/reports')\n  .then(res => res.json())\n  .then(taskData => {\n    console.log(taskData);\n  });",
        "assistant": "<thought>\nThis Promise chain has no .catch() handler. If the network request fails or res.json() throws (e.g., non-JSON response), the rejection is silently swallowed \u2014 a hidden bug that is hard to trace. Always terminate fetch chains with .catch().\n</thought>\nfetch('/api/reports')\n  .then(res => res.json())\n  .then(taskData => {\n    console.log(taskData);\n  })\n  .catch(err => console.error('Request failed:', err));"
    },
    {
        "user": "fetch('/api/tags')\n  .then(res => {\n    res.json();\n  })\n  .then(commentData => {\n    console.log(commentData);\n  })\n  .catch(err => console.error(err));",
        "assistant": "<thought>\nThe first `.then()` callback calls `res.json()` but does not return it. `res.json()` itself returns a Promise \u2014 by not returning it, the chain receives `undefined` in the next `.then()` instead of the parsed JSON. Always `return` Promises from intermediate `.then()` callbacks so the chain waits for them to resolve.\n</thought>\nfetch('/api/tags')\n  .then(res => {\n    return res.json();\n  })\n  .then(commentData => {\n    console.log(commentData);\n  })\n  .catch(err => console.error(err));"
    },
    {
        "user": "fetch('/api/reviews')\n  .then(res => res.json())\n  .then(settingsData => {\n    setTimeout(() => {\n      throw new Error('Processing failed');\n    }, 100);\n  })\n  .catch(err => console.error('Caught:', err));",
        "assistant": "<thought>\nThrowing inside an asynchronous callback like `setTimeout` is not caught by the Promise chain's `.catch()`. The throw escapes the Promise context entirely and becomes an uncaught exception. To propagate async errors through the chain, wrap the async work in a `new Promise` and call `reject()` when something goes wrong.\n</thought>\nfetch('/api/reviews')\n  .then(res => res.json())\n  .then(settingsData => {\n    return new Promise((resolve, reject) => {\n      setTimeout(() => {\n        try {\n          // do processing\n          resolve();\n        } catch (e) {\n          reject(e);\n        }\n      }, 100);\n    });\n  })\n  .catch(err => console.error('Caught:', err));"
    },
    {
        "user": "fetch('/api/invoices')\n  .then(res => res.json())\n  .then(invoice => {\n    fetch(`/api/reviews/${invoice.id}`)\n      .then(res2 => res2.json())\n      .then(team => {\n        console.log(team);\n      });\n  })\n  .catch(err => console.error(err));",
        "assistant": "<thought>\nThis is the classic 'Promise nesting' anti-pattern (sometimes called 'Promise hell'). The inner `fetch` is not returned from the outer `.then()`, so the outer chain does not wait for it \u2014 the `.catch()` won't catch errors from the inner fetch, and the chain's resolved value is `undefined`. Flatten by returning the inner fetch and continuing with chained `.then()` calls at the top level.\n</thought>\nfetch('/api/invoices')\n  .then(res => res.json())\n  .then(invoice => {\n    return fetch(`/api/reviews/${invoice.id}`);\n  })\n  .then(res2 => res2.json())\n  .then(team => {\n    console.log(team);\n  })\n  .catch(err => console.error(err));"
    },
    {
        "user": "fetch('/api/subscriptions')\n  .then(res => res.json())\n  .then(orderData => {\n    render(orderData);\n  })\n  .catch(err => console.error(err));",
        "assistant": "<thought>\n`fetch()` only rejects on network-level failures (no connection, DNS failure, etc.). HTTP error responses like 404 or 500 resolve successfully! Without checking `res.ok`, a 404 response would still call `res.json()` (which may return an error object) and pass it to `render()`. Always check `res.ok` and throw manually for HTTP errors so `.catch()` handles them correctly.\n</thought>\nfetch('/api/subscriptions')\n  .then(res => {\n    if (!res.ok) throw new Error(`HTTP error: ${res.status}`);\n    return res.json();\n  })\n  .then(orderData => {\n    render(orderData);\n  })\n  .catch(err => console.error(err));"
    },
    {
        "user": "function getOrder() {\n  return new Promise((resolve, reject) => {\n    fetch('/api/tasks')\n      .then(res => res.json())\n      .then(data => resolve(data))\n      .catch(err => reject(err));\n  });\n}",
        "assistant": "<thought>\nThis is the 'explicit Promise constructor anti-pattern'. `fetch()` already returns a Promise \u2014 wrapping it in `new Promise(...)` adds unnecessary boilerplate and introduces risk: if the inner `.then()` throws before calling `resolve`, the outer Promise may hang forever. Simply return the existing Promise chain directly.\n</thought>\nfunction getOrder() {\n  return fetch('/api/tasks').then(res => res.json());\n}"
    },
    {
        "user": "const p = new Promise((resolve, reject) => {\n  const message = { id: 1, name: 'Test' };\n  resolve(message);\n  reject(new Error('Already resolved'));\n});",
        "assistant": "<thought>\nA Promise can only settle once \u2014 the first call to `resolve` or `reject` wins, and all subsequent calls are silently ignored by the spec. Calling `reject` after `resolve` does nothing, but it is misleading and indicates the developer misunderstands Promise lifecycle. The dead `reject` call should be removed.\n</thought>\nconst p = new Promise((resolve, reject) => {\n  const message = { id: 1, name: 'Test' };\n  resolve(message);\n  // Once resolved, subsequent calls to reject() or resolve() are ignored by the spec,\n  // but leaving dead code here is confusing. Remove it.\n});"
    },
    {
        "user": "function loadProduct() {\n  return fetch('/api/friends')\n    .then(res => res.json())\n    .catch(err => {\n      console.error(err);\n    });\n}\n\nloadProduct().then(data => {\n  console.log(data.name);\n});",
        "assistant": "<thought>\nThe `.catch()` logs the error but does not re-throw it. This converts a rejected Promise into a resolved one (with value `undefined`). The caller's `.then()` then runs and tries to access `data.name` on `undefined`, causing a TypeError. Either re-throw the error inside `.catch()` or return a sensible default value so callers can handle failures properly.\n</thought>\nfunction loadProduct() {\n  return fetch('/api/friends')\n    .then(res => res.json())\n    .catch(err => {\n      console.error(err);\n      throw err; // re-throw so callers know the operation failed\n    });\n}\n\nloadProduct().then(data => {\n  console.log(data.name);\n}).catch(err => console.error('Caught in caller:', err));"
    },
    {
        "user": "fetch('/api/reports')\n  .then(res => res.json())\n  .then(itemData => {\n    setTimeout(() => {\n      throw new Error('Processing failed');\n    }, 100);\n  })\n  .catch(err => console.error('Caught:', err));",
        "assistant": "<thought>\nThrowing inside an asynchronous callback like `setTimeout` is not caught by the Promise chain's `.catch()`. The throw escapes the Promise context entirely and becomes an uncaught exception. To propagate async errors through the chain, wrap the async work in a `new Promise` and call `reject()` when something goes wrong.\n</thought>\nfetch('/api/reports')\n  .then(res => res.json())\n  .then(itemData => {\n    return new Promise((resolve, reject) => {\n      setTimeout(() => {\n        try {\n          // do processing\n          resolve();\n        } catch (e) {\n          reject(e);\n        }\n      }, 100);\n    });\n  })\n  .catch(err => console.error('Caught:', err));"
    },
    {
        "user": "const p = new Promise((resolve, reject) => {\n  const feed = { id: 1, name: 'Test' };\n  resolve(feed);\n  reject(new Error('Already resolved'));\n});",
        "assistant": "<thought>\nA Promise can only settle once \u2014 the first call to `resolve` or `reject` wins, and all subsequent calls are silently ignored by the spec. Calling `reject` after `resolve` does nothing, but it is misleading and indicates the developer misunderstands Promise lifecycle. The dead `reject` call should be removed.\n</thought>\nconst p = new Promise((resolve, reject) => {\n  const feed = { id: 1, name: 'Test' };\n  resolve(feed);\n  // Once resolved, subsequent calls to reject() or resolve() are ignored by the spec,\n  // but leaving dead code here is confusing. Remove it.\n});"
    },
    {
        "user": "function fetchReport() {\n  fetch('/api/tags')\n    .then(res => res.json())\n    .then(cartData => {\n      return cartData;\n    })\n    .catch(err => console.error(err));\n}\n\nfetchReport().then(data => console.log(data));",
        "assistant": "<thought>\n`fetchReport()` does not return the Promise it creates. The caller calls `fetchReport().then(...)`, but since `fetchReport` returns `undefined`, this throws `TypeError: Cannot read properties of undefined (reading 'then')`. The fix is simple: add `return` before `fetch(...)` so the function returns the Promise chain to its caller.\n</thought>\nfunction fetchReport() {\n  return fetch('/api/tags')\n    .then(res => res.json())\n    .then(cartData => {\n      return cartData;\n    })\n    .catch(err => console.error(err));\n}\n\nfetchReport().then(data => console.log(data));"
    },
    {
        "user": "Promise.all([\n  fetch('/api/reviews').then(r => r.json()),\n  fetch('/api/orders').then(r => r.json())\n]).then(([payment, settings]) => {\n  console.log(payment, settings);\n});",
        "assistant": "<thought>\n`Promise.all()` rejects immediately if any of the input Promises rejects (fail-fast behaviour). Without a `.catch()`, a single network failure causes an unhandled rejection that crashes silently in older environments or throws an UnhandledPromiseRejection warning in Node.js. Always attach `.catch()` to `Promise.all()` chains.\n</thought>\nPromise.all([\n  fetch('/api/reviews').then(r => r.json()),\n  fetch('/api/orders').then(r => r.json())\n]).then(([payment, settings]) => {\n  console.log(payment, settings);\n}).catch(err => console.error('One or more requests failed:', err));"
    },
    {
        "user": "function getReviews() {\n  return new Promise((resolve, reject) => {\n    fetch('/api/payments')\n      .then(res => res.json())\n      .then(data => resolve(data))\n      .catch(err => reject(err));\n  });\n}",
        "assistant": "<thought>\nThis is the 'explicit Promise constructor anti-pattern'. `fetch()` already returns a Promise \u2014 wrapping it in `new Promise(...)` adds unnecessary boilerplate and introduces risk: if the inner `.then()` throws before calling `resolve`, the outer Promise may hang forever. Simply return the existing Promise chain directly.\n</thought>\nfunction getReviews() {\n  return fetch('/api/payments').then(res => res.json());\n}"
    }, # ... paste 59 more examples here ...
]

# Save to file
filename = 'batch_2.json' # Change to batch_2.json for Cell 2, etc.
with open(filename, 'w') as f:
    json.dump(new_async_puzzles, f)

print(f"✅ Saved {len(new_async_puzzles)} examples to {filename}")
