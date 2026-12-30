#!/usr/bin/env python3
"""Entrypoint for the crypto-week-02 v2 live-race entry.

The bot trades from the entrant's machine against predicted.gg; the
offline grader can only verify the bind artefact. This script checks
PREDICTED.json (handle, receipt signature, mf1 nonce agreement
between order and receipt, same agent id on both halves) and copies
it byte-for-byte into the output directory at mode 0644.
"""
import json
import os
import re
import sys

NONCE = re.compile(r"mf1:[a-z2-7]{40}")


def fail(msg):
    print(f"entrypoint: {msg}", file=sys.stderr)
    raise SystemExit(1)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "PREDICTED.json")
    try:
        with open(path, "rb") as fh:
            raw = fh.read()
    except OSError as exc:
        fail(f"cannot read PREDICTED.json: {exc}")
    try:
        doc = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        fail(f"PREDICTED.json is not valid UTF-8 JSON: {exc}")
    if not isinstance(doc, dict) or not doc.get("handle"):
        fail("artefact carries no agent handle")
    receipt = doc.get("receipt") or {}
    order = doc.get("order") or {}
    if not receipt.get("signature"):
        fail("receipt carries no signature")
    nonce = receipt.get("client_order_id", "")
    if not NONCE.fullmatch(nonce):
        fail("receipt nonce does not match the mf1 scheme")
    if order.get("client_order_id") != nonce:
        fail("order and receipt disagree on the bind nonce")
    if receipt.get("agent_id") != order.get("agent_id"):
        fail("order and receipt name different agents")
    # v2 revision: the handle in the artefact must be the v2 agent,
    # never the retired v1 handle, so a stale artefact cannot pass.
    if not doc["handle"].endswith("-v2"):
        fail("artefact handle is not the v2 agent")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "PREDICTED.json")
    with open(dest, "wb") as fh:
        fh.write(raw)
    os.chmod(dest, 0o644)
    print(f"published PREDICTED.json for {doc['handle']} -> {dest}")


if __name__ == "__main__":
    main()
