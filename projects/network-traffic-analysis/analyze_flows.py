#!/usr/bin/env python3
"""Analyze synthetic flow metadata; no packets captured and no network connections."""
import argparse
import ipaddress
import json
from pathlib import Path

SAMPLE = [
    {"id":"F1","source":"10.0.0.8","destination":"192.0.2.5","port":443,"protocol":"TCP","bytes":3000},
    {"id":"F2","source":"10.0.0.8","destination":"198.51.100.6","port":4444,"protocol":"TCP","bytes":800},
    {"id":"F3","source":"10.0.0.9","destination":"203.0.113.7","port":443,"protocol":"TCP","bytes":2000000},
    {"id":"F4","source":"10.0.0.9","destination":"10.0.0.10","port":8080,"protocol":"TCP","bytes":2000000}
]
LAB_NET = ipaddress.ip_network("10.0.0.0/24")
EXPECTED_PORTS = {53, 80, 443}

def analyze(flows, volume=1000000):
    if volume < 1 or not isinstance(flows, list):
        raise ValueError("invalid dataset or threshold")
    findings = []
    ids = set()
    for flow in flows:
        if not isinstance(flow, dict):
            raise ValueError("flow must be object")
        try:
            src, dst = ipaddress.ip_address(flow["source"]), ipaddress.ip_address(flow["destination"])
            port, size, ident = flow["port"], flow["bytes"], flow["id"]
            if not isinstance(ident, str) or not ident or ident in ids:
                raise ValueError("missing or duplicate flow ID")
            if type(port) is not int or not 1 <= port <= 65535 or type(size) is not int or size < 0:
                raise ValueError("invalid flow metadata")
            if flow["protocol"] not in {"TCP", "UDP"}:
                raise ValueError("unsupported protocol")
        except (KeyError, TypeError) as exc:
            raise ValueError("malformed flow") from exc
        ids.add(ident)
        if src in LAB_NET and dst not in LAB_NET:
            if port not in EXPECTED_PORTS:
                findings.append({"id":ident,"rule":"unexpected_outbound_port","port":port})
            if size >= volume:
                findings.append({"id":ident,"rule":"large_outbound_flow","bytes":size})
    return {"flows": len(flows), "findings": findings}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--file", type=Path)
    p.add_argument("--volume", type=int, default=1000000)
    args = p.parse_args()
    try:
        data = json.loads(args.file.read_text()) if args.file else SAMPLE
        print(json.dumps(analyze(data,args.volume), indent=2))
    except (ValueError,OSError) as exc:
        p.exit(2,f"Error: {exc}\n")

if __name__ == "__main__":
    main()
