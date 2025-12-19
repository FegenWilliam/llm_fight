"""
LLM Startup Simulator - 2050 Edition
Build your AI empire in the post-boom era!

It's 2050. The AI boom is long gone. AIs are now commonplace, and even smaller
companies can build them using standardized AI Compute Kits. Can you compete?
"""

import json
import random
import math
from dataclasses import dataclass, field, asdict
from typing import List, Dict, Optional
from enum import Enum


class Architecture(Enum):
    """Available model architectures"""
    TRANSFORMER = "Transformer"
    IMPROVED_TRANSFORMER = "Improved Transformer"
    MOE = "Mixture of Experts"
    NEXT_GEN = "Next-Gen Architecture"


class TrainingStatus(Enum):
    """Status of a training run"""
    NOT_STARTED = "not_started"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"


@dataclass
class ComputeKit:
    """A standardized AI Compute Kit"""
    name: str
    compute_per_month: int  # Compute units provided per month
    purchase_price: float
    monthly_cost: float  # Operating cost per month


# Available Compute Kit models (2050 standard offerings)
COMPUTE_KITS = {
    "Starter Kit": ComputeKit("Starter Kit", 10, 500_000, 50_000),
    "Professional Kit": ComputeKit("Professional Kit", 50, 2_000_000, 200_000),
    "Enterprise Kit": ComputeKit("Enterprise Kit", 200, 7_000_000, 700_000),
    "Data Center Kit": ComputeKit("Data Center Kit", 1000, 30_000_000, 3_000_000),
}


@dataclass
class Resources:
    """Player resources"""
    money: float = 100_000_000  # Start with $100M
    compute_kits: Dict[str, int] = field(default_factory=dict)  # Kit name -> quantity

    def total_monthly_compute(self) -> int:
        """Calculate total compute available per month"""
        total = 0
        for kit_name, quantity in self.compute_kits.items():
            if kit_name in COMPUTE_KITS:
                total += COMPUTE_KITS[kit_name].compute_per_month * quantity
        return total

    def monthly_cost(self) -> float:
        """Calculate monthly operating costs"""
        total = 0
        for kit_name, quantity in self.compute_kits.items():
            if kit_name in COMPUTE_KITS:
                total += COMPUTE_KITS[kit_name].monthly_cost * quantity
        return total


@dataclass
class LLMModel:
    """Represents a trained LLM"""
    name: str
    parameters: float  # In billions
    architecture: Architecture
    quality_score: float = 0.0  # 0-100, higher is better
    training_cost: float = 0.0
    is_deployed: bool = False

    def get_user_satisfaction(self) -> float:
        """How much users like this model (0-1)"""
        return min(1.0, self.quality_score / 100.0)

    def monthly_inference_cost(self, active_users: int) -> float:
        """Cost to serve users per month"""
        base_cost_per_million_users = self.parameters * 10_000
        return (active_users / 1_000_000) * base_cost_per_million_users


@dataclass
class TrainingRun:
    """Represents an active model training run"""
    model_name: str
    target_parameters: float  # Billions
    architecture: Architecture
    compute_allocated: int  # Compute units per month
    data_quality: float  # 1.0 = basic, higher = better
    data_quantity: float  # Trillion tokens

    status: TrainingStatus = TrainingStatus.NOT_STARTED
    progress: float = 0.0  # 0.0 to 1.0
    months_remaining: int = 0
    total_cost: float = 0.0

    def calculate_training_time(self) -> int:
        """Calculate training time in months"""
        # Larger models and more data take longer
        # More compute reduces time
        base_months = math.sqrt(self.target_parameters) * math.log10(self.data_quantity + 1)
        compute_speedup = max(1, self.compute_allocated / 50)
        return max(1, int(base_months / compute_speedup))

    def calculate_cost(self) -> float:
        """Calculate total training cost"""
        months = self.calculate_training_time()
        # Compute cost is already paid via monthly kit fees
        # But we charge for data if quality is high
        data_cost = max(0, (self.data_quality - 1.0) * self.data_quantity * 1_000_000)
        return data_cost

    def calculate_quality(self) -> float:
        """Calculate final model quality score"""
        size_factor = math.log10(self.target_parameters + 1) * 10
        arch_factor = {
            Architecture.TRANSFORMER: 1.0,
            Architecture.IMPROVED_TRANSFORMER: 1.3,
            Architecture.MOE: 1.6,
            Architecture.NEXT_GEN: 2.0
        }[self.architecture]
        data_factor = math.sqrt(self.data_quality) * math.log10(self.data_quantity + 1)
        compute_factor = min(2.0, math.log10(self.compute_allocated + 1))

        base_quality = size_factor * arch_factor * data_factor * compute_factor
        randomness = random.uniform(0.85, 1.15)

        return min(100.0, base_quality * randomness)


@dataclass
class Market:
    """Represents the AI market state"""
    total_addressable_market: int = 1_000_000_000
    market_awareness: float = 0.2  # Higher in 2050

    def calculate_user_growth(self, model_quality: float, current_users: int) -> int:
        """Calculate monthly user growth"""
        available_market = int(self.total_addressable_market * self.market_awareness)
        remaining_market = available_market - current_users

        if remaining_market <= 0:
            return 0

        growth_rate = model_quality * 0.1
        organic_growth = int(current_users * growth_rate * 0.05)
        new_user_acquisition = int(remaining_market * growth_rate * 0.02)

        return organic_growth + new_user_acquisition


@dataclass
class ResearchProject:
    """Research to unlock new capabilities"""
    name: str
    description: str
    cost: float  # Money cost
    unlocks: Architecture


@dataclass
class Company:
    """The player's AI startup"""
    name: str
    resources: Resources = field(default_factory=Resources)
    models: List[LLMModel] = field(default_factory=list)
    deployed_model: Optional[LLMModel] = None
    active_users: int = 0
    total_users: int = 0

    # Research
    unlocked_architectures: List[Architecture] = field(
        default_factory=lambda: [Architecture.TRANSFORMER]
    )

    # Training
    active_training: Optional[TrainingRun] = None

    # Business metrics
    monthly_revenue: float = 0.0

    def calculate_monthly_revenue(self) -> float:
        """Calculate revenue from users"""
        paying_users = int(self.active_users * 0.05)  # 5% conversion
        return paying_users * 20  # $20/month


class Game:
    """Main game controller"""

    def __init__(self, company_name: str):
        self.company = Company(name=company_name)
        self.market = Market()
        self.current_month = 0
        self.game_over = False
        self.game_over_reason = ""

        # Research tree
        self.available_research: List[ResearchProject] = [
            ResearchProject(
                name="Transformer Improvements",
                description="Optimize transformer architecture for 30% better efficiency",
                cost=5_000_000,
                unlocks=Architecture.IMPROVED_TRANSFORMER
            ),
            ResearchProject(
                name="Mixture of Experts",
                description="Develop sparse MoE architecture for massive scale",
                cost=20_000_000,
                unlocks=Architecture.MOE
            ),
            ResearchProject(
                name="Next-Gen Architecture",
                description="Revolutionary architecture beyond transformers",
                cost=100_000_000,
                unlocks=Architecture.NEXT_GEN
            ),
        ]

    def advance_month(self):
        """Progress the game by one month"""
        self.current_month += 1

        # Calculate costs
        operational_cost = self.company.resources.monthly_cost()

        # Calculate revenue
        self.company.monthly_revenue = self.company.calculate_monthly_revenue()

        # Inference costs
        inference_cost = 0.0
        if self.company.deployed_model:
            inference_cost = self.company.deployed_model.monthly_inference_cost(
                self.company.active_users
            )

        # Net change
        net_change = self.company.monthly_revenue - operational_cost - inference_cost
        self.company.resources.money += net_change

        # Update active training
        if self.company.active_training:
            self._progress_training()

        # Update user growth
        if self.company.deployed_model:
            new_users = self.market.calculate_user_growth(
                self.company.deployed_model.get_user_satisfaction(),
                self.company.active_users
            )
            self.company.active_users += new_users
            self.company.total_users = max(self.company.total_users, self.company.active_users)

        # Market evolution
        self.market.market_awareness = min(1.0, self.market.market_awareness * 1.01)

        # Check game over
        if self.company.resources.money < 0:
            self.game_over = True
            self.game_over_reason = "Bankruptcy! You ran out of money."

    def _progress_training(self):
        """Update active training run"""
        if not self.company.active_training:
            return

        training = self.company.active_training

        if training.status == TrainingStatus.NOT_STARTED:
            training.status = TrainingStatus.IN_PROGRESS
            training.months_remaining = training.calculate_training_time()
            training.total_cost = training.calculate_cost()

        if training.status == TrainingStatus.IN_PROGRESS:
            training.months_remaining -= 1
            total_months = training.calculate_training_time()
            training.progress = 1.0 - (training.months_remaining / total_months) if total_months > 0 else 1.0

            if training.months_remaining <= 0:
                # Training complete!
                training.status = TrainingStatus.COMPLETED
                quality = training.calculate_quality()

                new_model = LLMModel(
                    name=training.model_name,
                    parameters=training.target_parameters,
                    architecture=training.architecture,
                    quality_score=quality,
                    training_cost=training.total_cost
                )

                self.company.models.append(new_model)
                print(f"\n🎉 Training complete! {training.model_name} achieved quality score: {quality:.1f}/100")
                self.company.active_training = None

    def buy_compute_kit(self, kit_name: str, quantity: int = 1) -> tuple[bool, str]:
        """Purchase compute kits"""
        if kit_name not in COMPUTE_KITS:
            return False, f"Unknown compute kit: {kit_name}"

        kit = COMPUTE_KITS[kit_name]
        cost = kit.purchase_price * quantity

        if cost > self.company.resources.money:
            return False, f"Not enough money! Need ${cost:,.0f}"

        self.company.resources.money -= cost
        if kit_name not in self.company.resources.compute_kits:
            self.company.resources.compute_kits[kit_name] = 0
        self.company.resources.compute_kits[kit_name] += quantity

        return True, (f"Purchased {quantity}x {kit_name} for ${cost:,.0f}\n"
                     f"  +{kit.compute_per_month * quantity} compute/month\n"
                     f"  +${kit.monthly_cost * quantity:,.0f}/month operating cost")

    def start_training(self, name: str, params: float, architecture: Architecture,
                      compute_units: int, data_quality: float, data_quantity: float) -> tuple[bool, str]:
        """Start a new training run"""
        if self.company.active_training:
            return False, "Already training a model! Wait for it to complete."

        available_compute = self.company.resources.total_monthly_compute()
        if compute_units > available_compute:
            return False, (f"Not enough compute! Have {available_compute} compute/month available, "
                         f"need {compute_units}")

        if architecture not in self.company.unlocked_architectures:
            return False, f"Architecture {architecture.value} not unlocked!"

        training = TrainingRun(
            model_name=name,
            target_parameters=params,
            architecture=architecture,
            compute_allocated=compute_units,
            data_quality=data_quality,
            data_quantity=data_quantity
        )

        cost = training.calculate_cost()
        if cost > self.company.resources.money:
            return False, f"Not enough money for data! Need ${cost:,.0f}"

        self.company.resources.money -= cost
        self.company.active_training = training

        months = training.calculate_training_time()
        return True, (f"Started training {name} ({params}B parameters)!\n"
                     f"  Will take {months} month{'s' if months != 1 else ''}\n"
                     f"  Data cost: ${cost:,.0f}")

    def deploy_model(self, model_name: str) -> tuple[bool, str]:
        """Deploy a model to production"""
        model = next((m for m in self.company.models if m.name == model_name), None)
        if not model:
            return False, f"Model {model_name} not found!"

        if self.company.deployed_model:
            self.company.deployed_model.is_deployed = False

        model.is_deployed = True
        self.company.deployed_model = model
        return True, f"Deployed {model_name}! Quality: {model.quality_score:.1f}/100"

    def unlock_research(self, project_name: str) -> tuple[bool, str]:
        """Unlock a research project"""
        project = next((p for p in self.available_research if p.name == project_name), None)
        if not project:
            return False, f"Research project {project_name} not found!"

        if project.unlocks in self.company.unlocked_architectures:
            return False, f"{project.name} already unlocked!"

        if project.cost > self.company.resources.money:
            return False, f"Not enough money! Need ${project.cost:,.0f}"

        self.company.resources.money -= project.cost
        self.company.unlocked_architectures.append(project.unlocks)
        return True, f"Unlocked {project.name}! Can now train {project.unlocks.value} models."

    def save_game(self, filename: str = "savegame.json") -> tuple[bool, str]:
        """Save game state to JSON file"""
        try:
            save_data = {
                "company_name": self.company.name,
                "current_month": self.current_month,
                "money": self.company.resources.money,
                "compute_kits": self.company.resources.compute_kits,
                "models": [
                    {
                        "name": m.name,
                        "parameters": m.parameters,
                        "architecture": m.architecture.value,
                        "quality_score": m.quality_score,
                        "training_cost": m.training_cost,
                        "is_deployed": m.is_deployed
                    }
                    for m in self.company.models
                ],
                "deployed_model_name": self.company.deployed_model.name if self.company.deployed_model else None,
                "active_users": self.company.active_users,
                "total_users": self.company.total_users,
                "unlocked_architectures": [arch.value for arch in self.company.unlocked_architectures],
                "active_training": None if not self.company.active_training else {
                    "model_name": self.company.active_training.model_name,
                    "target_parameters": self.company.active_training.target_parameters,
                    "architecture": self.company.active_training.architecture.value,
                    "compute_allocated": self.company.active_training.compute_allocated,
                    "data_quality": self.company.active_training.data_quality,
                    "data_quantity": self.company.active_training.data_quantity,
                    "status": self.company.active_training.status.value,
                    "progress": self.company.active_training.progress,
                    "months_remaining": self.company.active_training.months_remaining,
                    "total_cost": self.company.active_training.total_cost
                },
                "monthly_revenue": self.company.monthly_revenue,
                "market_awareness": self.market.market_awareness
            }

            with open(filename, 'w') as f:
                json.dump(save_data, f, indent=2)

            return True, f"Game saved to {filename}"
        except Exception as e:
            return False, f"Failed to save game: {str(e)}"

    def load_game(self, filename: str = "savegame.json") -> tuple[bool, str]:
        """Load game state from JSON file"""
        try:
            with open(filename, 'r') as f:
                save_data = json.load(f)

            # Restore company
            self.company.name = save_data["company_name"]
            self.current_month = save_data["current_month"]
            self.company.resources.money = save_data["money"]
            self.company.resources.compute_kits = save_data["compute_kits"]

            # Restore models
            self.company.models = []
            for m_data in save_data["models"]:
                model = LLMModel(
                    name=m_data["name"],
                    parameters=m_data["parameters"],
                    architecture=Architecture(m_data["architecture"]),
                    quality_score=m_data["quality_score"],
                    training_cost=m_data["training_cost"],
                    is_deployed=m_data["is_deployed"]
                )
                self.company.models.append(model)

            # Restore deployed model
            if save_data["deployed_model_name"]:
                self.company.deployed_model = next(
                    (m for m in self.company.models if m.name == save_data["deployed_model_name"]),
                    None
                )
            else:
                self.company.deployed_model = None

            # Restore users
            self.company.active_users = save_data["active_users"]
            self.company.total_users = save_data["total_users"]

            # Restore research
            self.company.unlocked_architectures = [
                Architecture(arch) for arch in save_data["unlocked_architectures"]
            ]

            # Restore active training
            if save_data["active_training"]:
                t_data = save_data["active_training"]
                self.company.active_training = TrainingRun(
                    model_name=t_data["model_name"],
                    target_parameters=t_data["target_parameters"],
                    architecture=Architecture(t_data["architecture"]),
                    compute_allocated=t_data["compute_allocated"],
                    data_quality=t_data["data_quality"],
                    data_quantity=t_data["data_quantity"],
                    status=TrainingStatus(t_data["status"]),
                    progress=t_data["progress"],
                    months_remaining=t_data["months_remaining"],
                    total_cost=t_data["total_cost"]
                )
            else:
                self.company.active_training = None

            # Restore other data
            self.company.monthly_revenue = save_data["monthly_revenue"]
            self.market.market_awareness = save_data["market_awareness"]

            return True, f"Game loaded from {filename}"
        except FileNotFoundError:
            return False, f"Save file {filename} not found!"
        except Exception as e:
            return False, f"Failed to load game: {str(e)}"

    def get_status(self) -> str:
        """Get current game status"""
        lines = [
            f"\n{'='*60}",
            f"  {self.company.name} - Month {self.current_month} - Year 2050",
            f"{'='*60}",
            f"\n💰 FINANCES:",
            f"  Cash: ${self.company.resources.money:,.0f}",
            f"  Monthly Revenue: ${self.company.monthly_revenue:,.0f}",
            f"  Monthly Costs: ${self.company.resources.monthly_cost():,.0f}",
            f"  Net: ${self.company.monthly_revenue - self.company.resources.monthly_cost():,.0f}/month",
            f"\n🖥️  COMPUTE KITS:",
        ]

        if not self.company.resources.compute_kits:
            lines.append("  No compute kits purchased yet")
        else:
            for kit_name, quantity in self.company.resources.compute_kits.items():
                kit = COMPUTE_KITS[kit_name]
                lines.append(f"  • {quantity}x {kit_name}: "
                           f"{kit.compute_per_month * quantity} compute/month")

        total_compute = self.company.resources.total_monthly_compute()
        lines.append(f"  TOTAL: {total_compute} compute/month available")

        lines.append(f"\n🤖 MODELS:")

        if not self.company.models:
            lines.append("  No models trained yet")
        else:
            for model in self.company.models:
                status = " [DEPLOYED]" if model.is_deployed else ""
                lines.append(f"  • {model.name}: {model.parameters:.0f}B params, "
                           f"Q:{model.quality_score:.1f}/100{status}")

        if self.company.active_training:
            t = self.company.active_training
            lines.extend([
                f"\n⚙️  TRAINING IN PROGRESS:",
                f"  {t.model_name} ({t.target_parameters:.0f}B parameters)",
                f"  Progress: {t.progress*100:.0f}% ({t.months_remaining} months remaining)",
                f"  Architecture: {t.architecture.value}",
                f"  Using: {t.compute_allocated} compute/month",
            ])

        lines.extend([
            f"\n👥 USERS:",
            f"  Active Users: {self.company.active_users:,}",
            f"  Total Users: {self.company.total_users:,}",
            f"  Market Awareness: {self.market.market_awareness*100:.1f}%",
            f"\n🔬 UNLOCKED ARCHITECTURES:",
        ])

        for arch in self.company.unlocked_architectures:
            lines.append(f"  ✓ {arch.value}")

        lines.append(f"\n{'='*60}\n")

        return "\n".join(lines)


def main():
    """Main game loop"""
    print("\n" + "="*60)
    print("  🤖 LLM STARTUP SIMULATOR - 2050 EDITION 🚀")
    print("="*60)
    print("\nIt's 2050. The AI boom is history. AIs are everywhere.")
    print("Thanks to standardized AI Compute Kits, even small companies")
    print("can train models. You have $100M. Can you compete?")
    print("\n" + "="*60 + "\n")

    # Check if there's a save file
    try:
        with open("savegame.json", 'r') as f:
            load_existing = input("Found existing save game. Load it? (y/n): ").strip().lower()
            if load_existing == 'y':
                temp_game = Game("temp")
                success, msg = temp_game.load_game()
                if success:
                    game = temp_game
                    print(f"\n{msg}\n")
                else:
                    print(f"\n{msg}")
                    print("Starting new game...\n")
                    company_name = input("Enter your company name: ").strip() or "AI Dynamics"
                    game = Game(company_name)
            else:
                company_name = input("Enter your company name: ").strip() or "AI Dynamics"
                game = Game(company_name)
    except FileNotFoundError:
        company_name = input("Enter your company name: ").strip() or "AI Dynamics"
        game = Game(company_name)

    while not game.game_over:
        print(game.get_status())

        print("ACTIONS:")
        print("  1. Buy Compute Kits")
        print("  2. Create a Model")
        print("  3. Research and Development")
        print("  4. Advance Month")
        print("  5. Save")
        print("  6. Quit")

        choice = input("\nWhat do you want to do? ").strip()

        if choice == "1":
            print("\nAvailable Compute Kits:")
            for i, (name, kit) in enumerate(COMPUTE_KITS.items(), 1):
                print(f"  {i}. {name}")
                print(f"     Purchase: ${kit.purchase_price:,.0f} | "
                      f"Monthly: ${kit.monthly_cost:,.0f} | "
                      f"Compute: {kit.compute_per_month}/month")

            try:
                kit_idx = int(input("\nChoose kit (1-4): ")) - 1
                kit_names = list(COMPUTE_KITS.keys())
                if 0 <= kit_idx < len(kit_names):
                    quantity = int(input("How many? "))
                    success, msg = game.buy_compute_kit(kit_names[kit_idx], quantity)
                    print(f"\n{msg}")
                else:
                    print("\nInvalid choice!")
            except ValueError:
                print("\nInvalid input!")

        elif choice == "2":
            available_compute = game.company.resources.total_monthly_compute()
            if available_compute == 0:
                print("\nYou need to buy compute kits first!")
                continue

            if game.company.active_training:
                print("\nAlready training a model! Wait for it to complete.")
                continue

            print("\n=== CREATE A MODEL ===")
            name = input("Model name? ").strip()
            if not name:
                print("Name required!")
                continue

            try:
                print(f"\nAvailable compute: {available_compute} units/month")
                params = float(input("Parameters in billions (e.g., 7, 70, 175)? "))

                print("\nAvailable architectures:")
                for i, arch in enumerate(game.company.unlocked_architectures, 1):
                    print(f"  {i}. {arch.value}")
                arch_idx = int(input("Choose architecture: ")) - 1

                if not (0 <= arch_idx < len(game.company.unlocked_architectures)):
                    print("\nInvalid choice!")
                    continue

                architecture = game.company.unlocked_architectures[arch_idx]

                print("\nTraining Configuration:")
                compute = int(input(f"Compute to allocate (max {available_compute}): "))
                data_quality = float(input("Data quality multiplier (1.0=basic, 2.0=curated, 3.0=premium): "))
                data_quantity = float(input("Data quantity in trillion tokens (e.g., 1.0, 5.0, 10.0): "))

                success, msg = game.start_training(name, params, architecture, compute,
                                                   data_quality, data_quantity)
                print(f"\n{msg}")
            except ValueError:
                print("\nInvalid input!")

        elif choice == "3":
            print("\n=== RESEARCH & DEVELOPMENT ===")
            print("\nAvailable research projects:")
            for i, project in enumerate(game.available_research, 1):
                unlocked = "✓" if project.unlocks in game.company.unlocked_architectures else " "
                print(f"  {unlocked} {i}. {project.name} - ${project.cost:,.0f}")
                print(f"      {project.description}")

            try:
                idx = int(input("\nChoose project (0 to cancel): "))
                if idx == 0:
                    continue
                if 1 <= idx <= len(game.available_research):
                    success, msg = game.unlock_research(game.available_research[idx - 1].name)
                    print(f"\n{msg}")
                else:
                    print("\nInvalid choice!")
            except ValueError:
                print("\nInvalid input!")

        elif choice == "4":
            game.advance_month()
            print(f"\n📅 Advanced to month {game.current_month}")

        elif choice == "5":
            success, msg = game.save_game()
            print(f"\n{msg}")

        elif choice == "6":
            save_prompt = input("\nSave before quitting? (y/n): ").strip().lower()
            if save_prompt == 'y':
                success, msg = game.save_game()
                print(f"\n{msg}")
            print("\nThanks for playing!")
            break

        else:
            print("\nInvalid choice!")

        if not game.game_over and choice in ["1", "2", "3", "4"]:
            input("\nPress Enter to continue...")

    if game.game_over:
        print("\n" + "="*60)
        print("  GAME OVER")
        print("="*60)
        print(f"\n{game.game_over_reason}")
        print(f"\nFinal stats:")
        print(f"  Months survived: {game.current_month}")
        print(f"  Total users: {game.company.total_users:,}")
        print(f"  Models trained: {len(game.company.models)}")


if __name__ == "__main__":
    main()
