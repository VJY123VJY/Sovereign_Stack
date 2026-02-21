import os
import json
from datetime import datetime, timezone

class BucketStore:
    def __init__(self, root_dir=None):
        if root_dir is None:
            # Use absolute path based on the file location
            base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            self.root_dir = os.path.join(base_dir, "bucket", "artifacts")
        else:
            self.root_dir = root_dir
        os.makedirs(self.root_dir, exist_ok=True)

    def persist_artifact(self, trace_id, category, data):
        """
        Persists a deterministic artifact of a decision or event.
        Category can be 'success' or 'failure'.
        """
        utc_now = datetime.now(timezone.utc)
        timestamp_str = utc_now.strftime("%Y%m%d_%H%M%S")
        filename = os.path.join(self.root_dir, f"{category}_{trace_id}_{timestamp_str}.json")
        
        artifact = {
            "metadata": {
                "trace_id": trace_id,
                "category": category,
                "timestamp": utc_now.isoformat() + "Z"
            },
            "data": data
        }
        
        try:
            with open(filename, "w") as f:
                json.dump(artifact, f, indent=2)
            return filename
        except Exception as e:
            print(f"BUCKET ERROR: Failed to persist artifact: {str(e)}")
            return None

if __name__ == "__main__":
    # Test bucket
    bs = BucketStore()
    path = bs.persist_artifact("test-trace", "success", {"msg": "Initial bucket test"})
    print(f"Artifact persisted at {path}")
