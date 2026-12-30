#!/usr/bin/env python3
"""Publish the predicted.gg bind artefact for this live-race entry.

Trading happens on the entrant's own machine; the grader runs
offline and can only check the artefact. Before copying
PREDICTED.json to the output directory this entrypoint validates
the artefact's internal consistency: a handle, a signed receipt,
and one mf1 nonce shared by the order and receipt halves.
"""
import json
import os
import re
import sys

NONCE_RE = re.compile(r"^mf1:[a-z2-7]{40}$")


def die(reason):
    sys.stderr.write("bind artefact rejected: " + reason + "\n")
    sys.exit(1)


def load_artefact(folder):
    target = os.path.join(folder, "PREDICTED.json")
    try:
        with open(target, "rb") as handle:
            blob = handle.read()
    except OSError as err:
        die("cannot open PREDICTED.json (%s)" % err)
    try:
        parsed = json.loads(blob.decode("utf-8"))
    except Exception as err:
        die("PREDICTED.json does not parse (%s)" % err)
    if not isinstance(parsed, dict):
        die("artefact root is not an object")
    return blob, parsed


def check_artefact(doc):
    handle = doc.get("handle")
    if not handle:
        die("no agent handle recorded")
    receipt = doc.get("receipt") or {}
    order = doc.get("order") or {}
    if not receipt.get("signature"):
        die("receipt is unsigned")
    nonce = receipt.get("client_order_id") or ""
    if not NONCE_RE.match(nonce):
        die("receipt nonce is outside the mf1 scheme")
    if order.get("client_order_id") != nonce:
        die("order nonce differs from receipt nonce")
    if receipt.get("agent_id") != order.get("agent_id"):
        die("order and receipt belong to different agents")
    # Guard against publishing the retired v1 artefact by mistake:
    # this entry only ever binds the v2 fresh agent.
    if not str(handle).endswith("-v2"):
        die("artefact handle is not the v2 agent")
    return handle


def publish(blob, handle):
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    dest = os.path.join(out, "PREDICTED.json")
    with open(dest, "wb") as sink:
        sink.write(blob)
    os.chmod(dest, 0o644)
    print("PREDICTED.json for %s written to %s" % (handle, dest))


def main():
    folder = os.path.dirname(os.path.abspath(__file__))
    blob, doc = load_artefact(folder)
    handle = check_artefact(doc)
    publish(blob, handle)


if __name__ == "__main__":
    main()
