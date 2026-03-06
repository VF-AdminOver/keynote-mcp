"""
Utility modules for Keynote-MCP
"""

from .applescript_runner import AppleScriptRunner
from .error_handler import (
    KeynoteError, 
    AppleScriptError, 
    FileOperationError, 
    ParameterError,
    validate_slide_number,
    validate_coordinates,
    validate_file_path,
    sanitize_text_input
)

__all__ = [
    'AppleScriptRunner', 
    'KeynoteError', 
    'AppleScriptError', 
    'FileOperationError',
    'ParameterError',
    'validate_slide_number',
    'validate_coordinates', 
    'validate_file_path',
    'sanitize_text_input'
] 