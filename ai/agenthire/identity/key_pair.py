from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives.serialization import Encoding, PublicFormat
from pydantic import BaseModel, ConfigDict


class KeyPair(BaseModel):
    model_config = ConfigDict(arbitrary_types_allowed=True)

    private_key: Ed25519PrivateKey
    public_key: str

    @classmethod
    def generate(cls) -> "KeyPair":
        private_key = Ed25519PrivateKey.generate()
        public_bytes = private_key.public_key().public_bytes(Encoding.Raw, PublicFormat.Raw)
        return cls(private_key=private_key, public_key=public_bytes.hex())
