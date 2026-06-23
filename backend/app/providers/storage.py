import hashlib
from dataclasses import dataclass


@dataclass
class StoredObject:
    uri: str
    sha256: str
    size_bytes: int


class LocalObjectStorage:
    def put_bytes(self, tenant_id: str, case_id: str, filename: str, data: bytes) -> StoredObject:
        digest = hashlib.sha256(data).hexdigest()
        uri = f"local://{tenant_id}/{case_id}/{digest[:12]}-{filename}"
        return StoredObject(uri=uri, sha256=digest, size_bytes=len(data))
