"""
Metaverse Cognition Framework
AI system for developing and maintaining coherent identities across virtual worlds
Author: Pranay M
"""

import ollama
import json
import hashlib
from datetime import datetime
from pathlib import Path
from dataclasses import dataclass, field, asdict
from typing import List, Dict
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt
from rich.progress import Progress, SpinnerColumn, TextColumn
import sys

console = Console()
MODEL = "llama3.2"
DATA_DIR = Path("metaverse_data")
DATA_DIR.mkdir(exist_ok=True)


@dataclass
class VirtualIdentity:
    """A coherent identity in virtual space"""
    id: str
    name: str
    core_traits: List[str]
    values: List[str]
    memories: List[Dict] = field(default_factory=list)
    relationships: Dict = field(default_factory=dict)
    skills: List[str] = field(default_factory=list)
    world_adaptations: Dict = field(default_factory=dict)


@dataclass
class VirtualWorld:
    """Definition of a virtual world"""
    id: str
    name: str
    genre: str
    social_norms: List[str]
    aesthetic: str
    purpose: str


PRESET_WORLDS = [
    VirtualWorld("fantasy_realm", "Fantasy Realm", "fantasy",
                 ["Honor-based", "Guild loyalties"], "Medieval-magical", "Adventure"),
    VirtualWorld("cyber_city", "Cyber City", "sci-fi",
                 ["Corporate allegiance", "Techno-meritocracy"], "Neon-noir", "Work/entertainment"),
    VirtualWorld("social_plaza", "Social Plaza", "social",
                 ["Casual friendly", "Inclusive"], "Bright, varied", "Social connection"),
    VirtualWorld("creative_canvas", "Creative Canvas", "artistic",
                 ["Creative expression", "Experimentation"], "Abstract", "Artistic expression")
]


class IdentityManager:
    """Manage identities across virtual worlds"""
    
    def __init__(self):
        self.file = DATA_DIR / "identities.json"
        self.identities = json.loads(self.file.read_text()) if self.file.exists() else {}
    
    def save(self):
        self.file.write_text(json.dumps(self.identities, indent=2, default=str))
    
    def create_identity(self, params: Dict) -> VirtualIdentity:
        """Create new virtual identity"""
        identity_id = f"id_{hashlib.md5(params['name'].encode()).hexdigest()[:8]}"
        identity = VirtualIdentity(
            id=identity_id, name=params['name'],
            core_traits=params.get('traits', []), values=params.get('values', []),
            skills=params.get('skills', [])
        )
        self.identities[identity_id] = asdict(identity)
        self.save()
        return identity
    
    def adapt_to_world(self, identity_id: str, world: VirtualWorld) -> str:
        """Adapt identity to a virtual world"""
        identity = self.identities.get(identity_id)
        if not identity:
            return "Identity not found"
        
        prompt = f"""Adapt this identity to a virtual world:

IDENTITY: {identity['name']} | Traits: {identity['core_traits']} | Values: {identity['values']}
TARGET WORLD: {world.name} ({world.genre}) | Norms: {world.social_norms} | Purpose: {world.purpose}

Generate: Adapted Appearance, Behavioral Adaptations, Communication Style, Goals, Relationship Approach"""

        response = ollama.generate(model=MODEL, prompt=prompt)
        self.identities[identity_id].setdefault('world_adaptations', {})[world.id] = response['response'][:500]
        self.save()
        return response['response']


class CognitiveContinuityEngine:
    """Maintain cognitive continuity across worlds"""
    
    def __init__(self):
        self.file = DATA_DIR / "cognitive_state.json"
        self.state = json.loads(self.file.read_text()) if self.file.exists() else {"history": []}
    
    def save(self):
        self.file.write_text(json.dumps(self.state, indent=2, default=str))
    
    def world_transition(self, from_world: str, to_world: str, identity: Dict) -> str:
        """Handle cognitive transition between worlds"""
        prompt = f"""Model cognitive transition:
FROM: {from_world} | TO: {to_world} | IDENTITY: {identity.get('name')}

Model: Memory Consolidation, Emotional Carryover, Goal Continuity, Identity Anchoring, Adaptation Process"""

        response = ollama.generate(model=MODEL, prompt=prompt)
        self.state["history"].append({"from": from_world, "to": to_world, "timestamp": datetime.now().isoformat()})
        self.save()
        return response['response']
    
    def maintain_coherence(self, identity: Dict, experiences: List[str]) -> str:
        """Maintain identity coherence"""
        prompt = f"""Maintain identity coherence:
IDENTITY: {json.dumps(identity, default=str)[:800]}
EXPERIENCES: {json.dumps(experiences)}

Analyze: Core Stability, Growth vs Drift, Memory Integration, Coherence Score (0-1)"""

        response = ollama.generate(model=MODEL, prompt=prompt)
        return response['response']


class MetaverseMemory:
    """Memory system across virtual worlds"""
    
    def __init__(self):
        self.file = DATA_DIR / "memories.json"
        self.memories = json.loads(self.file.read_text()) if self.file.exists() else []
    
    def save(self):
        self.file.write_text(json.dumps(self.memories, indent=2, default=str))
    
    def store(self, world: str, event: str, emotional: float, importance: float):
        self.memories.append({
            "world": world, "event": event, "emotional": emotional,
            "importance": importance, "timestamp": datetime.now().isoformat()
        })
        self.save()
    
    def recall(self, cue: str, world: str = None) -> str:
        relevant = self.memories[-10:]
        if world:
            relevant = [m for m in relevant if m.get('world') == world]
        
        prompt = f"""Recall memories for cue: {cue}
MEMORIES: {json.dumps(relevant, default=str)}

Generate naturalistic memory recall with associations and emotional coloring."""
        
        response = ollama.generate(model=MODEL, prompt=prompt)
        return response['response']


class MetaverseSocialIntelligence:
    """Social cognition across virtual worlds"""
    
    def analyze_context(self, world: str, situation: str) -> str:
        prompt = f"""Analyze social context in {world}: {situation}
Determine: Social Norms, Power Dynamics, Communication Codes, Appropriate Actions"""
        response = ollama.generate(model=MODEL, prompt=prompt)
        return response['response']


class WorldModeler:
    """Model virtual worlds"""
    
    def model_world(self, description: str) -> str:
        prompt = f"""Create cognitive model of virtual world: {description}
Model: Physical Rules, Social Structure, Power Structure, Cultural Norms, Opportunities, Navigation"""
        response = ollama.generate(model=MODEL, prompt=prompt)
        return response['response']


def show_banner():
    console.print(Panel("""
╔══════════════════════════════════════════════════════════════╗
║          🌌 Metaverse Cognition Framework 🌌                 ║
║       Coherent Identity Across Virtual Worlds                ║
║                    Author: Pranay M                          ║
╚══════════════════════════════════════════════════════════════╝
    """, style="bold magenta"))


def show_menu():
    table = Table(title="Metaverse Cognition", show_header=False, box=None)
    table.add_column("Option", style="cyan")
    table.add_column("Description")
    for opt, desc in [("1", "👤 Create Identity"), ("2", "🌍 View Worlds"), ("3", "🔄 Adapt to World"),
                      ("4", "🚀 World Transition"), ("5", "🧠 Coherence Check"), ("6", "💭 Store Memory"),
                      ("7", "🔍 Recall Memories"), ("8", "👥 Social Analysis"), ("9", "🗺️ Model World"), ("0", "🚪 Exit")]:
        table.add_row(opt, desc)
    console.print(table)


identity_manager = IdentityManager()
continuity = CognitiveContinuityEngine()
memory = MetaverseMemory()
social = MetaverseSocialIntelligence()
world_modeler = WorldModeler()
current_identity = None
current_world = None


def create_identity():
    global current_identity
    params = {
        "name": Prompt.ask("Identity name"),
        "traits": [t.strip() for t in Prompt.ask("Core traits (comma-sep)").split(",")],
        "values": [v.strip() for v in Prompt.ask("Core values (comma-sep)").split(",")],
        "skills": [s.strip() for s in Prompt.ask("Skills (comma-sep)").split(",")]
    }
    identity = identity_manager.create_identity(params)
    current_identity = asdict(identity)
    console.print(f"[green]Created: {identity.name} ({identity.id})[/green]")


def view_worlds():
    table = Table(title="Virtual Worlds")
    table.add_column("ID", style="cyan"); table.add_column("Name"); table.add_column("Genre"); table.add_column("Purpose")
    for w in PRESET_WORLDS:
        table.add_row(w.id, w.name, w.genre, w.purpose)
    console.print(table)


def adapt_to_world():
    global current_world
    if not current_identity:
        console.print("[yellow]Create identity first[/yellow]"); return
    view_worlds()
    world = next((w for w in PRESET_WORLDS if w.id == Prompt.ask("World ID")), None)
    if not world:
        console.print("[red]World not found[/red]"); return
    current_world = world
    with Progress(SpinnerColumn(), TextColumn("Adapting...")) as p:
        p.add_task("", total=None)
        result = identity_manager.adapt_to_world(current_identity['id'], world)
    console.print(Panel(result, title=f"Adaptation to {world.name}"))


def world_transition():
    if not current_identity:
        console.print("[yellow]Create identity first[/yellow]"); return
    from_w, to_w = Prompt.ask("From world", default="real world"), Prompt.ask("To world", default="Fantasy Realm")
    with Progress(SpinnerColumn(), TextColumn("Transitioning...")) as p:
        p.add_task("", total=None)
        result = continuity.world_transition(from_w, to_w, current_identity)
    console.print(Panel(result, title="World Transition"))


def coherence_check():
    if not current_identity:
        console.print("[yellow]Create identity first[/yellow]"); return
    experiences = [m.get('event', '') for m in memory.memories[-5:]] or [Prompt.ask("Recent experience")]
    with Progress(SpinnerColumn(), TextColumn("Checking...")) as p:
        p.add_task("", total=None)
        result = continuity.maintain_coherence(current_identity, experiences)
    console.print(Panel(result, title="Coherence Analysis"))


def store_memory_cmd():
    memory.store(Prompt.ask("World", default="unknown"), Prompt.ask("Event"),
                 float(Prompt.ask("Emotional (-1 to 1)", default="0")),
                 float(Prompt.ask("Importance (0-1)", default="0.5")))
    console.print("[green]Memory stored[/green]")


def recall_memories():
    with Progress(SpinnerColumn(), TextColumn("Recalling...")) as p:
        p.add_task("", total=None)
        result = memory.recall(Prompt.ask("Recall cue"), Prompt.ask("World filter (optional)", default="") or None)
    console.print(Panel(result, title="Memory Recall"))


def social_analysis():
    with Progress(SpinnerColumn(), TextColumn("Analyzing...")) as p:
        p.add_task("", total=None)
        result = social.analyze_context(Prompt.ask("World", default="Social Plaza"), Prompt.ask("Situation"))
    console.print(Panel(result, title="Social Analysis"))


def model_world():
    with Progress(SpinnerColumn(), TextColumn("Modeling...")) as p:
        p.add_task("", total=None)
        result = world_modeler.model_world(Prompt.ask("Describe world"))
    console.print(Panel(result, title="World Model"))


def main():
    show_banner()
    try:
        ollama.list()
    except:
        console.print("[red]Ollama not running. Start with: ollama serve[/red]"); sys.exit(1)
    
    actions = {"1": create_identity, "2": view_worlds, "3": adapt_to_world, "4": world_transition,
               "5": coherence_check, "6": store_memory_cmd, "7": recall_memories, "8": social_analysis, "9": model_world}
    while True:
        show_menu()
        choice = Prompt.ask("\nSelect", default="0")
        if choice == "0":
            console.print("[yellow]See you across the metaverse! 🌌[/yellow]"); break
        elif choice in actions:
            actions[choice]()
        else:
            console.print("[red]Invalid option[/red]")
        console.print("\n" + "="*60 + "\n")


if __name__ == "__main__":
    main()
