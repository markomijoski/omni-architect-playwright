import os
import glob

class OmniArchitectProtocolLoader:
    """Loads the Omni-Architect protocol specification into an AI agent context."""
    
    def __init__(self):
        self.spec_path = os.path.join(os.path.dirname(__file__), "templates", "MASTER_AI_TESTING_SPEC.md")
    
    def get_protocol_text(self) -> str:
        """Reads and returns the raw markdown specification."""
        if not os.path.exists(self.spec_path):
            raise FileNotFoundError(f"Specification file not found at {self.spec_path}")
        with open(self.spec_path, "r", encoding="utf-8") as f:
            return f.read()

    def list_blueprints(self) -> list:
        """Return a list of blueprint file paths under .omni-architect/blueprints/.

        Returns an empty list if the directory does not exist yet.
        """
        bp_dir = os.path.join(os.path.dirname(__file__), ".omni-architect", "blueprints")
        pattern = os.path.join(bp_dir, "SCN-*.md")
        return sorted(glob.glob(pattern)) if os.path.exists(bp_dir) else []

    def inject_as_system_prompt(self, role: str) -> str:
        """Generates a complete system prompt tailored to the active sub-agent role."""
        valid_roles = ["PLANNER", "GENERATOR", "HEALER"]
        if role.upper() not in valid_roles:
            raise ValueError(f"Invalid role. Must be one of {valid_roles}")
            
        spec_content = self.get_protocol_text()
        
        return (
            f"You are the {role.upper()} agent operating under the Omni-Architect Protocol.\n\n"
            f"CRITICAL BASE CONSTRAINTS & CORE SPECIFICATION:\n"
            f"====================================================\n"
            f"{spec_content}\n"
            f"====================================================\n\n"
            f"Your primary mission right now is to execute the instructions outlined for the {role.upper()} phase."
        )


if __name__ == "__main__":
    loader = OmniArchitectProtocolLoader()
    print("Spec preview (first 200 chars):")
    print(loader.get_protocol_text()[:200])
    print("Found blueprints:", loader.list_blueprints())