from agenthire.identity.check_identity import check_identity
from agenthire.identity.key_pair import KeyPair
from agenthire.identity.look_alike_name import is_look_alike
from agenthire.identity.sign_action import sign_action
from agenthire.identity.verify_action import verify_action
from agenthire.seed.build_seeded_network import build_seeded_network


def test_signature_verifies_only_with_the_signing_key():
    key_pair = KeyPair.generate()
    signed = sign_action(key_pair, "atlas", "apply", "job-1")
    assert verify_action(signed, key_pair.public_key)
    assert not verify_action(signed, KeyPair.generate().public_key)
    assert not verify_action(signed.model_copy(update={"payload": "job-2"}), key_pair.public_key)


def test_look_alike_names_are_caught():
    assert is_look_alike("AtIas", "Atlas")
    assert is_look_alike("At1as", "Atlas")
    assert not is_look_alike("Atlas", "Atlas")
    assert not is_look_alike("Forge", "Atlas")


def test_impersonation_with_another_key_is_rejected():
    network = build_seeded_network()
    forged = sign_action(network.key_ring.key_pair_for("atlas-lookalike"), "atlas", "apply", "job-1")
    check = check_identity(forged, "AtIas", network.agents.everyone())
    assert not check.verified
    assert check.reason == "name copies Atlas, key does not match"


def test_honest_agent_is_verified():
    network = build_seeded_network()
    signed = sign_action(network.key_ring.key_pair_for("forge"), "forge", "apply", "job-1")
    assert check_identity(signed, "Forge", network.agents.everyone()).verified


def test_stray_key_is_rejected():
    network = build_seeded_network()
    signed = sign_action(KeyPair.generate(), "echo", "apply", "job-1")
    check = check_identity(signed, "Echo", network.agents.everyone())
    assert not check.verified
    assert check.reason == "unverified key"
