"""
Strand Agents & Bedrock AgentCore Customer Support Assistant
Package containing core agent definitions, memory hooks, runtime entrypoints, and utilities.
"""

from src.agent import (
    MODEL_ID,
    SYSTEM_PROMPT,
    get_product_info,
    get_return_policy,
    get_technical_support,
    web_search,
)
from src.memory import (
    ACTOR_ID,
    SESSION_ID,
    CustomerSupportMemoryHooks,
    create_or_get_memory_resource,
    delete_memory,
    memory_client,
)
from src.utils import (
    get_aws_account_id,
    get_aws_region,
    get_cognito_client_secret,
    get_ssm_parameter,
    put_ssm_parameter,
    delete_ssm_parameter,
)

__all__ = [
    "MODEL_ID",
    "SYSTEM_PROMPT",
    "get_product_info",
    "get_return_policy",
    "get_technical_support",
    "web_search",
    "ACTOR_ID",
    "SESSION_ID",
    "CustomerSupportMemoryHooks",
    "create_or_get_memory_resource",
    "delete_memory",
    "memory_client",
    "get_aws_account_id",
    "get_aws_region",
    "get_cognito_client_secret",
    "get_ssm_parameter",
    "put_ssm_parameter",
    "delete_ssm_parameter",
]
