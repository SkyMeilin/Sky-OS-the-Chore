from pathlib import Path
from mcp.server.fastmcp import FastMCP  # pyright: ignore[reportMissingImports, reportUnknownVariableType, reportAttributeAccessIssue]

app: FastMCP = FastMCP("SkyOS")  # pyright: ignore[reportUnknownVariableType]
root = Path(__file__).resolve().parent.parent


@app.tool()  # pyright: ignore[reportUnknownMemberType, reportUntypedFunctionDecorator]
def skyos_projekte() -> list[str]:
    """Erfasst Projektordner und Git-Metadaten."""

    result: list[str] = []

    for p in sorted(root.iterdir()):
        if p.name.startswith("."):
            continue

        if p.is_symlink() or p.is_junction():
            continue

        if p.is_dir():
            g = p / ".git"

            status = (
                "Git-Ordner" if g.is_dir()
                else "Git-Datei" if g.is_file()
                else "kein Git-Marker"
            )

            result.append(f"{p.name} | {status}")

    return result


if __name__ == "__main__":
    app.run(transport="stdio")  # pyright: ignore[reportUnknownMemberType]