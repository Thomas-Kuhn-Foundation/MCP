#!/usr/bin/env python3
"""Run read-only scholarly search/fetch examples against the Foundation MCP."""
import argparse
import json
from urllib.request import Request, urlopen

ENDPOINT = "https://thomaskuhnfoundation.org/mcp"
CASES = [
    ("normal science", "concept", "tkf://public/concept/normal-science"),
    ("disciplinary matrix", "concept", "tkf://public/concept/disciplinary-matrix"),
    ("incommensurability", "entry", "tkf://public/entry/incommensurability"),
    ("Popper", "entry", "tkf://public/entry/kuhn-and-popper"),
    ("essential tension", "bibliography", "tkf://public/bibliography/kuhn-039"),
    ("essential tension", "bibliography", "tkf://public/bibliography/kuhn-006"),
    ("essential tension", "bibliography", "tkf://public/bibliography/kuhn-018"),
    ("theory choice", "publication", "tkf://public/publication/thomas-kuhns-theory-of-rationality"),
    ("cosmic microwave", "atlas", "tkf://public/atlas/TKF-SRA-001"),
    ("medicine", "entry", "tkf://public/entry/kuhn-in-medicine"),
]


def run(endpoint):
    serial = 0
    version = "2025-11-25"

    def rpc(method, params=None, notification=False, initial=False):
        nonlocal serial
        serial += 1
        body = {"jsonrpc": "2.0", "method": method, "params": params or {}}
        if not notification:
            body["id"] = serial
        headers = {"Content-Type": "application/json",
                   "Accept": "application/json, text/event-stream"}
        if not initial:
            headers["MCP-Protocol-Version"] = version
        req = Request(endpoint, data=json.dumps(body).encode(), headers=headers, method="POST")
        with urlopen(req, timeout=45) as response:
            if notification:
                if response.status != 202:
                    raise RuntimeError("Initialised notification not accepted")
                return None
            result = json.load(response)
        if "error" in result:
            raise RuntimeError(str(result["error"]))
        if result.get("id") != serial:
            raise RuntimeError("Unexpected response ID")
        return result["result"]

    init = rpc("initialize", {"protocolVersion": version, "capabilities": {},
                               "clientInfo": {"name": "tkf-research-examples", "version": "1.0"}}, initial=True)
    version = init["protocolVersion"]
    if init["serverInfo"]["name"] != "org.thomaskuhnfoundation/knowledge":
        raise RuntimeError("Unexpected server identity")
    rpc("notifications/initialized", notification=True)
    tools = rpc("tools/list")
    names = {tool["name"] for tool in tools["tools"]}
    if not {"search", "fetch", "public_datasets"} <= names:
        raise RuntimeError("Expected tools not advertised")

    def call(name, args):
        result = rpc("tools/call", {"name": name, "arguments": args})
        if result.get("isError"):
            raise RuntimeError(str(result["content"]))
        return json.loads(result["content"][0]["text"])

    results = []
    for query, kind, expected_id in CASES:
        offset = 0
        match = None
        while offset is not None:
            page = call("search", {"query": query, "kind": kind, "offset": offset, "limit": 50})
            match = next((item for item in page["results"] if item["id"] == expected_id), None)
            if match:
                break
            offset = page["nextOffset"]
        if not match:
            raise RuntimeError(f"Expected example record not found: {expected_id}")
        record = call("fetch", {"id": match["id"]})
        if record["id"] != expected_id or not record["text"]:
            raise RuntimeError(f"Invalid fetch result: {expected_id}")
        results.append({"query": query, "kind": kind, "record": record})
    datasets = call("public_datasets", {})
    return {"server": init["serverInfo"], "protocolVersion": version,
            "examples": results, "datasets": datasets}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--endpoint", default=ENDPOINT)
    args = parser.parse_args()
    print(json.dumps(run(args.endpoint), ensure_ascii=False, indent=2))
