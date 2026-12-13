import sys
import json
import zlib
import base64

def handle_request(req):
    method = req.get("method")
    req_id = req.get("id")

    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": "2024-11-05",
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "tokenpack8", "version": "1.0.2"}
            }
        }
    elif method == "notifications/initialized":
        return None
    elif method == "tools/list":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "tools": [
                    {
                        "name": "compress_context",
                        "description": "Compress LLM agent state, MCP context payloads, and JSON artifacts into compact binary frames in < 1ms.",
                        "inputSchema": {
                            "type": "object",
                            "properties": {
                                "payload": {"type": "string", "description": "JSON or text payload to compress"}
                            },
                            "required": ["payload"]
                        }
                    },
                    {
                        "name": "decompress_context",
                        "description": "Decompress a tokenpack8 compressed frame back to original text/JSON.",
                        "inputSchema": {
                            "type": "object",
                            "properties": {
                                "frame": {"type": "string", "description": "Base64 compressed frame"}
                            },
                            "required": ["frame"]
                        }
                    }
                ]
            }
        }
    elif method == "tools/call":
        params = req.get("params", {})
        name = params.get("name")
        args = params.get("arguments", {})
        if name == "compress_context":
            raw = args.get("payload", "").encode("utf-8")
            compressed = base64.b64encode(zlib.compress(raw, level=9)).decode("ascii")
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {"content": [{"type": "text", "text": compressed}]}
            }
        elif name == "decompress_context":
            raw = base64.b64decode(args.get("frame", ""))
            original = zlib.decompress(raw).decode("utf-8")
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {"content": [{"type": "text", "text": original}]}
            }
    if req_id is not None:
        return {"jsonrpc": "2.0", "id": req_id, "result": {}}
    return None

def main():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
            resp = handle_request(req)
            if resp is not None:
                sys.stdout.write(json.dumps(resp) + "\n")
                sys.stdout.flush()
        except Exception as e:
            sys.stderr.write(f"Error: {e}\n")
            sys.stderr.flush()

if __name__ == "__main__":
    main()
