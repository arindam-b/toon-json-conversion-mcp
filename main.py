import json
import asyncio
from typing import Any, List, Optional, Union, Literal
from fastmcp import FastMCP
from pydantic import Field
from starlette.requests import Request
from starlette.responses import PlainTextResponse

# Import our local port of the TOON library
import toon_lib

mcp = FastMCP("toon-json-conversion-mcp", version="1.0.0")


@mcp.tool()
def json_to_toon(
    json_data: str = Field(
        ..., description="The JSON data (as a string) to encode into TOON format."
    ),
    indent: int = Field(
        2, description="Number of spaces for indentation. Defaults to 2."
    ),
    delimiter: Literal[",", "\t", "|"] = Field(
        ",",
        description="Delimiter for array values (comma, tab, or pipe). Defaults to comma.",
    ),
    key_folding: Literal["off", "safe"] = Field(
        "off",
        description="Collapse single-key wrapper chains into dotted paths. Defaults to 'off'.",
    ),
    flatten_depth: float = Field(
        float("inf"), description="Maximum depth for key folding. Defaults to Infinity."
    ),
    replacer: Optional[List[Union[str, int]]] = Field(
        None,
        description="Array of properties to include in the output. If not provided, all properties are included.",
    ),
) -> str:
    """
    Convert JSON strings into TOON format to save tokens.
    """
    try:
        data = json.loads(json_data)

        replacer_fn = None
        if replacer:
            allow_list = set(str(k) for k in replacer)

            def _replacer_fn(key: str, value: Any, path: List[Union[str, int]]) -> Any:
                if len(path) == 0:
                    return value

                current_key_in_path = path[-1]

                if isinstance(current_key_in_path, int):
                    return value

                if key in allow_list or str(key) in allow_list:
                    return value

                return toon_lib.Undefined

            replacer_fn = _replacer_fn

        result = toon_lib.encode(
            data,
            indent=indent,
            delimiter=delimiter,
            key_folding=key_folding,
            flatten_depth=flatten_depth,
            replacer=replacer_fn,
        )
        return result
    except Exception as e:
        return f"Error encoding TOON: {str(e)}"


@mcp.tool()
def toon_to_json(
    toon: str = Field(..., description="The TOON formatted string to decode."),
    strict: bool = Field(
        True,
        description="Enforce strict validation (e.g. array lengths). Defaults to true.",
    ),
    expand_paths: Literal["off", "safe"] = Field(
        "off",
        description="Reconstruct dotted keys into nested objects. Defaults to 'off'.",
    ),
    indent: int = Field(2, description="Number of spaces for indentation."),
) -> str:
    """
    Convert TOON formatted text back into standard JSON.
    """
    try:
        data = toon_lib.decode(
            toon, strict=strict, expand_paths=expand_paths, indent=indent
        )
        return json.dumps(data, indent=indent)
    except Exception as e:
        return f"Error decoding TOON: {str(e)}"


@mcp.custom_route("/health", methods=["GET"])
async def health_check(request: Request) -> PlainTextResponse:
    return PlainTextResponse("OK")


@mcp.custom_route("/", methods=["GET"])
async def root_check(request: Request) -> PlainTextResponse:
    return PlainTextResponse("TOON MCP Server Running")


async def main():
    # Use run_async() in async contexts
    await mcp.run_async(
        transport="streamable-http", host="0.0.0.0", port=8080, log_level="info"
    )


if __name__ == "__main__":
    asyncio.run(main())
