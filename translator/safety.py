import re

def is_unsafe(command: str) -> bool:
    dangerous_patterns = [
        r"rm\s+-rf\s+\/",                     # rm -rf /
        r"rm\s+-rf\s+\*",                     # rm -rf *
        r"mkfs",                              # formatting drives
        r"dd\s+if=",                          # disk wipe
        r"shutdown",                          
        r"reboot",
        r"docker\s+system\s+prune\s+-a",      # full docker wipe
        r"drop\s+database",                   # dangerous SQL
        r"delete\s+from\s+\w+\s*;",           # full table wipe
    ]

    return any(re.search(pattern, command, flags=re.IGNORECASE)
               for pattern in dangerous_patterns)


def block_message() -> str:
    return "# ERROR: Command blocked for safety reasons."
