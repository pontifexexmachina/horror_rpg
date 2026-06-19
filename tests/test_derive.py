from __future__ import annotations

import io
import re
from contextlib import redirect_stdout
from typing import TYPE_CHECKING

import pytest

from dead_by_dawn_sim.cli import main as cli_main
from dead_by_dawn_sim.derive import derive_rules_compendium
from dead_by_dawn_sim.rules import Ruleset, load_ruleset

if TYPE_CHECKING:
    from pathlib import Path


@pytest.fixture(scope="module")
def ruleset() -> Ruleset:
    return load_ruleset()


@pytest.fixture(scope="module")
def compendium(ruleset: Ruleset) -> str:
    return derive_rules_compendium(ruleset)


def test_compendium_is_nonempty(compendium: str) -> None:
    assert compendium.strip()
    assert len(compendium) > 500


def test_compendium_marks_itself_auto_generated(compendium: str) -> None:
    assert "AUTO-GENERATED" in compendium
    assert "do not edit" in compendium.lower()


def test_compendium_reports_rules_version(compendium: str, ruleset: Ruleset) -> None:
    assert f"Rules version {ruleset.version}" in compendium


@pytest.mark.parametrize(
    "section",
    [
        "## Core Resolution",
        "## Stress, Panic, and Breakdown",
        "## Injury and Death",
        "## Conditions",
        "## Weapons",
        "## Actions",
        "## Talents",
        "## Player Archetypes",
        "## Adversaries",
    ],
)
def test_compendium_has_top_level_sections(compendium: str, section: str) -> None:
    assert section in compendium, f"missing section: {section}"


def test_every_action_has_a_section(compendium: str, ruleset: Ruleset) -> None:
    for action in ruleset.actions.values():
        assert f"### {action.name}" in compendium, f"missing action: {action.name}"


def test_every_talent_has_a_section(compendium: str, ruleset: Ruleset) -> None:
    for talent in ruleset.talents.values():
        assert f"### {talent.name}" in compendium, f"missing talent: {talent.name}"


def test_every_actor_appears(compendium: str, ruleset: Ruleset) -> None:
    for actor in ruleset.actors.values():
        assert f"### {actor.name}" in compendium, f"missing actor: {actor.name}"


def test_every_condition_name_appears(compendium: str, ruleset: Ruleset) -> None:
    for condition in ruleset.conditions.values():
        assert condition.name in compendium, f"missing condition name: {condition.name}"


def test_every_weapon_name_appears(compendium: str, ruleset: Ruleset) -> None:
    for weapon in ruleset.weapons.values():
        assert weapon.name in compendium, f"missing weapon name: {weapon.name}"


def test_core_constants_are_derived(compendium: str, ruleset: Ruleset) -> None:
    core = ruleset.core
    assert str(core.difficulties.challenging) in compendium
    assert str(core.difficulties.formidable) in compendium
    assert str(core.stress.panic_threshold) in compendium
    assert str(core.stress.breakdown_threshold) in compendium
    assert str(core.death.shrouds_to_die) in compendium
    assert f"d{ruleset.weapons['pistol'].damage_die}" in compendium


def test_shove_procedure_mentions_roll_prone_and_move(compendium: str) -> None:
    section = _extract_action_section(compendium, "### Shove")
    assert section is not None
    assert "Brawn" in section
    assert "Might" in section
    assert "move the target" in section.lower()
    assert "Prone" in section


def test_first_aid_procedure_mentions_spend_and_heal_thresholds(compendium: str) -> None:
    section = _extract_action_section(compendium, "### First Aid")
    assert section is not None
    assert "spend" in section.lower()
    assert "bandages" in section.lower()
    assert "On a success" in section
    assert "On a critical success" in section


def test_grit_procedure_clears_bleeding_and_heals(compendium: str) -> None:
    section = _extract_action_section(compendium, "### Grit")
    assert section is not None
    assert "formidable" in section.lower()
    assert "Bleeding" in section
    assert "heal" in section.lower()


def test_action_metadata_includes_cost_range_and_push(compendium: str) -> None:
    section = _extract_action_section(compendium, "### Attack")
    assert section is not None
    assert "**Cost**" in section
    assert "**Range**" in section
    assert "**Push**" in section
    assert "**Tags**" in section


def test_resource_gated_action_advertises_requirement(compendium: str) -> None:
    section = _extract_action_section(compendium, "### First Aid")
    assert section is not None
    assert "**Available when**" in section
    assert "bandages" in section.lower()


def test_revive_talent_includes_amount_and_once_per_actor(compendium: str, ruleset: Ruleset) -> None:
    final_girl = ruleset.talents["final_girl"]
    section = _extract_action_section(compendium, "### Final Girl")
    assert section is not None
    assert str(final_girl.effect.amount) in section
    assert "once per actor" in section.lower()


def test_compendium_is_deterministic(ruleset: Ruleset) -> None:
    first = derive_rules_compendium(ruleset)
    second = derive_rules_compendium(ruleset)
    assert first == second


def test_actor_stat_block_reports_stats_and_skills(compendium: str) -> None:
    section = _extract_action_section(compendium, "### Survivor")
    assert section is not None
    assert "**Stats**" in section
    assert "**Skills**" in section
    assert "Might" in section
    assert "Speed" in section
    assert "Wits" in section


def test_adversary_uses_die_at_zero_when_configured(compendium: str) -> None:
    section = _extract_action_section(compendium, "### Slasher")
    assert section is not None
    assert "dies at 0 HP" in section
    assert "ignores stress" in section


def test_player_archetype_uses_pc_track(compendium: str) -> None:
    section = _extract_action_section(compendium, "### Survivor")
    assert section is not None
    assert "PC death track" in section
    assert "tracks stress" in section


def test_cli_derive_subcommand_writes_file(tmp_path: Path, ruleset: Ruleset) -> None:
    output = tmp_path / "compendium.qmd"
    buffer = io.StringIO()
    with redirect_stdout(buffer):
        rc = cli_main(["derive", "--output", str(output)])
    assert rc == 0
    assert output.exists()
    text = output.read_text(encoding="utf-8")
    assert "AUTO-GENERATED" in text
    assert f"Rules version {ruleset.version}" in text
    assert "Wrote" in buffer.getvalue()


def test_cli_derive_creates_parent_directory(tmp_path: Path) -> None:
    nested = tmp_path / "nested" / "deep" / "compendium.qmd"
    with redirect_stdout(io.StringIO()):
        rc = cli_main(["derive", "--output", str(nested)])
    assert rc == 0
    assert nested.exists()


def _extract_action_section(compendium: str, header: str) -> str | None:
    pattern = re.compile(rf"^{re.escape(header)}\n(.*?)(?=^### |^## |\Z)", re.MULTILINE | re.DOTALL)
    match = pattern.search(compendium)
    return match.group(1) if match else None
