from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

from agenthire.models.signed_action import SignedAction


def verify_action(signed_action: SignedAction, public_key: str) -> bool:
    try:
        verifier = Ed25519PublicKey.from_public_bytes(bytes.fromhex(public_key))
        verifier.verify(bytes.fromhex(signed_action.signature), signed_action.signed_text())
    except (InvalidSignature, ValueError):
        return False
    return True
