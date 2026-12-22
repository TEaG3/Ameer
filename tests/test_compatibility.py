import unittest
from tools.validate_compatibility import validate_registry, version_number

def valid_registry():
    return {
        "schemaVersion": 3,
        "policy": {"activationAvailableInAmeer": False},
        "consoles": {
            "PS4": [{"status": "untested", "activationAvailable": False,
                     "exact": ["14.00"], "range": {"min": "4.74", "max": "14.04"},
                     "evidence": []}],
            "PS5": [{"status": "research-only", "activationAvailable": False,
                     "exact": ["14.20"], "evidence": ["https://example.org/research"]}],
        },
    }

class CompatibilityRegistryTests(unittest.TestCase):
    def test_version_number(self):
        self.assertEqual(version_number("14.04"), 140004)

    def test_rejects_noncanonical_versions(self):
        for value in ("14.4", "14", "14.100", "v14.04", "../14.04"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                version_number(value)

    def test_accepts_current_registry_shape(self):
        self.assertEqual(validate_registry(valid_registry()), [])

    def test_rejects_activation_flag(self):
        data = valid_registry()
        data["consoles"]["PS5"][0]["activationAvailable"] = True
        self.assertTrue(any("activationAvailable" in e for e in validate_registry(data)))

    def test_test_claim_requires_evidence(self):
        data = valid_registry()
        data["consoles"]["PS4"][0]["testedByAmeer"] = True
        self.assertTrue(any("testEvidence" in e for e in validate_registry(data)))

    def test_rejects_inverted_range(self):
        data = valid_registry()
        data["consoles"]["PS4"][0]["range"] = {"min": "14.04", "max": "4.74"}
        self.assertTrue(any("exceeds" in e for e in validate_registry(data)))

    def test_rejects_duplicate_exact_version(self):
        data = valid_registry()
        data["consoles"]["PS4"].append({"status": "unknown", "exact": ["14.00"]})
        self.assertTrue(any("duplicate exact" in e for e in validate_registry(data)))

if __name__ == "__main__":
    unittest.main()
