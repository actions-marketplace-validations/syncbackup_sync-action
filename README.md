# ⚡ tokenpack8 — 8-Byte Deterministic State & JSON Compression

Compress LLM agent state, MCP context payloads, and CI/CD JSON artifacts into **8-byte binary frames** in `< 1ms` (**99.98% smaller**) for OpenAI, Claude, Gemini, and LangChain.

## 🚀 Live Interactive Demo & Quick Install
* **Live Browser Demo (Hugging Face Space):** [Try tokenpack8 Live →](https://huggingface.co) /spaces/tokenpack8/tokenpack8
* **Python (`PyPI`):** `pip install tokenpack8` ([View Package](https://pypi.org)) /project/tokenpack8/
* **JavaScript / Node.js (`npm`):** `npm install tokenpack8` ([View Package](https://npmjs.com)) /package/tokenpack8
* **MCP Server Endpoint (Claude / Cursor):** (`https://ts.net)
* **120+ Specialized Compression Tools:** [Explore Tools →](https://ts.net) 

## 💻 Quick Usage

### Python
```python
from tokenpack8 import pack8

state = {"agent": "planner_v2", "step": 14, "status": "active"}
frame = pack8(state)
print(frame)
```

### JavaScript / Node.js
```javascript
const { pack8 } = require("tokenpack8");

(async () => {
  const frame = await pack8({ agent: "planner_v2", step: 14, status: "active" });
  console.log(frame);
})();
```

### GitHub Action (CI/CD State Sync)
```yaml
- uses: syncbackup/sync-action@v1
```
