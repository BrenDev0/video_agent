from dataclasses import dataclass
from enum import StrEnum
from typing import Any



class MessageRole(StrEnum):
    HUMAN = 'human'
    ASSISTANT = 'assistant'
    SYSTEM = 'system',
    TOOL = 'tool'

