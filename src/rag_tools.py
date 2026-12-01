from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KNOWLEDGE_FILE = (
    ROOT / "data" / "knowledge" / "etl_troubleshooting.txt"
)


def search_knowledge_base(error_type):
    """Retrieve troubleshooting guidance for a known error."""

    content = KNOWLEDGE_FILE.read_text(encoding="utf-8")

    sections = content.split("ISSUE:")

    for section in sections[1:]:
        heading = section.splitlines()[0].strip()

        if error_type.lower() in heading.lower():
            return {
                "found": True,
                "error_type": heading,
                "guidance": section.strip(),
                "source": "etl_troubleshooting.txt"
            }

    return {
        "found": False,
        "error_type": error_type,
        "message": "No matching troubleshooting guide found."
    }


if __name__ == "__main__":
    result = search_knowledge_base("ValueError")
    print(result)
