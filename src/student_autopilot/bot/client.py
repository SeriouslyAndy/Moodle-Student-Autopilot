"""Discord bot with a /deadlines command."""

from datetime import datetime, timezone

import discord
from discord import app_commands

from .. import config, storage
from ..models import Assignment
from ..processing.clean import upcoming

MAX_SHOWN = 10


def format_deadlines(assignments: list[Assignment]) -> str:
    if not assignments:
        return "No upcoming deadlines."
    lines = []
    for a in assignments[:MAX_SHOWN]:
        # Discord shows <t:...> in each reader's own time zone.
        due = f"<t:{int(a.due_at.timestamp())}:R>" if a.due_at else "no due date"
        lines.append(f"**{a.title[:80]}** ({a.course[:60]}): {due}")
    if len(assignments) > MAX_SHOWN:
        lines.append(f"...and {len(assignments) - MAX_SHOWN} more")
    return "\n".join(lines)


class AutopilotBot(discord.Client):
    def __init__(self) -> None:
        super().__init__(intents=discord.Intents.default())
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self) -> None:
        self.tree.add_command(deadlines)
        await self.tree.sync()
        # TODO: start a discord.ext.tasks loop here for automatic reminders.


@app_commands.command(description="Show upcoming Moodle deadlines")
async def deadlines(interaction: discord.Interaction) -> None:
    if not config.CLEAN_PATH.exists():
        message = "No data yet. Run the scrape and process steps first."
    else:
        assignments = storage.load_assignments(config.CLEAN_PATH)
        message = format_deadlines(upcoming(assignments, datetime.now(timezone.utc)))
    # Only the person who ran the command sees the reply.
    await interaction.response.send_message(message, ephemeral=True)


def run() -> None:
    AutopilotBot().run(config.require("DISCORD_TOKEN"))
