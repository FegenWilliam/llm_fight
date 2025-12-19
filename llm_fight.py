"""
LLM Startup Simulator - Build your AI empire!

A game where you start with capital and compete to build the best LLM.
Manage compute resources, train models, acquire users, and dominate the AI race.
"""

import random
from dataclasses import dataclass, field
from typing import List, Dict, Optional
from enum import Enum
import math


class Architecture(Enum):
    """Available model architectures"""
    TRANSFORMER = "Transformer"  # Base architecture
    IMPROVED_TRANSFORMER = "Improved Transformer"  # Better efficiency
    MOE = "Mixture of Experts"  # More capable, more expensive
    NEXT_GEN = "Next-Gen Architecture"  # Future breakthrough


class TrainingStatus(Enum):
    """Status of a training run"""
    NOT_STARTED = "not_started"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    FAILED = "failed"


@dataclass
class Resources:
    """Player resources"""
    money: float = 100_000_000  # Start with $100M
    compute_units: int = 0  # GPU/TPU clusters owned
    data_quality: float = 1.0  # 1.0 = basic web scrape, higher = curated
    data_quantity: float = 1.0  # Trillion tokens (1.0 = 1T tokens)
    researchers: int = 0  # Research team size
    engineers: int = 0  # Engineering team size

    def monthly_burn(self) -> float:
        """Calculate monthly operational costs"""
        # Compute: $100k per unit per month (realistic for H100 clusters)
        compute_cost = self.compute_units * 100_000
        # Researchers: $50k/month each (loaded cost)
        researcher_cost = self.researchers * 50_000
        # Engineers: $40k/month each
        engineer_cost = self.engineers * 40_000
        return compute_cost + researcher_cost + engineer_cost


@dataclass
class LLMModel:
    """Represents a trained LLM"""
    name: str
    parameters: float  # In billions
    architecture: Architecture
    quality_score: float = 0.0  # 0-100, higher is better
    training_cost: float = 0.0  # Total cost to train
    inference_cost_multiplier: float = 1.0  # Cost to serve per user
    is_deployed: bool = False

    def get_user_satisfaction(self) -> float:
        """How much users like this model (0-1)"""
        # Quality score scales to satisfaction
        return min(1.0, self.quality_score / 100.0)

    def monthly_inference_cost(self, active_users: int) -> float:
        """Cost to serve users per month"""
        # Assume average user makes 100 queries/month
        # Cost scales with model size and user count
        base_cost_per_million_users = self.parameters * 10_000  # $10k per B params per M users
        return (active_users / 1_000_000) * base_cost_per_million_users * self.inference_cost_multiplier


@dataclass
class TrainingRun:
    """Represents an active model training run"""
    model_name: str
    target_parameters: float  # Billions
    architecture: Architecture
    compute_allocated: int  # Compute units assigned
    data_quality: float
    data_quantity: float  # Trillion tokens to train on

    status: TrainingStatus = TrainingStatus.NOT_STARTED
    progress: float = 0.0  # 0.0 to 1.0
    months_remaining: int = 0
    total_cost: float = 0.0

    def calculate_training_time(self) -> int:
        """Calculate training time in months"""
        # Larger models take longer
        # More compute reduces time
        # Realistic: GPT-4 scale (~1.7T params) took months on huge clusters
        base_months = math.sqrt(self.target_parameters) * 2  # Scales with sqrt of params
        compute_speedup = max(1, self.compute_allocated / 10)  # 10 units = 1x baseline
        return max(1, int(base_months / compute_speedup))

    def calculate_cost(self) -> float:
        """Calculate total training cost"""
        # Cost = compute units * time * cost per unit-month
        months = self.calculate_training_time()
        compute_cost = self.compute_allocated * 100_000 * months

        # Data cost (if acquiring high quality data)
        data_cost = (self.data_quality - 1.0) * self.data_quantity * 1_000_000

        return compute_cost + max(0, data_cost)

    def calculate_quality(self) -> float:
        """Calculate final model quality score"""
        # Quality depends on: size, architecture, data quality & quantity, compute
        size_factor = math.log10(self.target_parameters + 1) * 10  # Larger = better
        arch_factor = {
            Architecture.TRANSFORMER: 1.0,
            Architecture.IMPROVED_TRANSFORMER: 1.2,
            Architecture.MOE: 1.4,
            Architecture.NEXT_GEN: 1.8
        }[self.architecture]
        data_factor = (self.data_quality * math.log10(self.data_quantity + 1)) / 2
        compute_factor = min(2.0, self.compute_allocated / 20)  # Diminishing returns

        base_quality = size_factor * arch_factor * data_factor * compute_factor
        # Add some randomness (research breakthroughs/setbacks)
        randomness = random.uniform(0.8, 1.2)

        return min(100.0, base_quality * randomness)


@dataclass
class Market:
    """Represents the AI market state"""
    total_addressable_market: int = 1_000_000_000  # 1B potential users
    early_adopters: int = 10_000_000  # 10M early adopters initially
    market_awareness: float = 0.1  # How many people know about AI assistants

    def calculate_user_growth(self, model_quality: float, current_users: int) -> int:
        """Calculate monthly user growth"""
        # Better models attract more users
        # Growth slows as you approach saturation
        available_market = int(self.total_addressable_market * self.market_awareness)
        remaining_market = available_market - current_users

        if remaining_market <= 0:
            return 0

        # Growth rate based on model quality
        growth_rate = model_quality * 0.1  # 10% monthly at perfect quality
        organic_growth = int(current_users * growth_rate)
        new_user_acquisition = int(remaining_market * growth_rate * 0.01)

        return organic_growth + new_user_acquisition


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
    unlocked_architectures: List[Architecture] = field(default_factory=lambda: [Architecture.TRANSFORMER])
    research_points: float = 0.0

    # Training
    active_training: Optional[TrainingRun] = None

    # Business metrics
    valuation: float = 100_000_000  # Start at $100M (seed/Series A)
    funding_rounds_completed: int = 1  # Already did seed
    monthly_revenue: float = 0.0

    def calculate_monthly_revenue(self) -> float:
        """Calculate revenue from users"""
        # Assume freemium model: 5% convert to $20/month
        paying_users = int(self.active_users * 0.05)
        return paying_users * 20


@dataclass
class ResearchProject:
    """Research to unlock new capabilities"""
    name: str
    description: str
    cost: float  # Research points needed
    unlocks: Architecture
    required_researchers: int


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
                description="Optimize transformer architecture for better efficiency",
                cost=50.0,
                unlocks=Architecture.IMPROVED_TRANSFORMER,
                required_researchers=5
            ),
            ResearchProject(
                name="Mixture of Experts",
                description="Develop sparse MoE architecture for massive scale",
                cost=150.0,
                unlocks=Architecture.MOE,
                required_researchers=15
            ),
            ResearchProject(
                name="Next-Gen Architecture",
                description="Revolutionary new architecture beyond transformers",
                cost=500.0,
                unlocks=Architecture.NEXT_GEN,
                required_researchers=30
            ),
        ]

    def advance_month(self):
        """Progress the game by one month"""
        self.current_month += 1

        # Calculate costs
        burn_rate = self.company.resources.monthly_burn()

        # Calculate revenue
        self.company.monthly_revenue = self.company.calculate_monthly_revenue()

        # Inference costs
        inference_cost = 0.0
        if self.company.deployed_model:
            inference_cost = self.company.deployed_model.monthly_inference_cost(
                self.company.active_users
            )

        # Net change
        net_change = self.company.monthly_revenue - burn_rate - inference_cost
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

        # Research progress
        if self.company.resources.researchers > 0:
            self.company.research_points += self.company.resources.researchers * 0.5

        # Market evolution
        self.market.market_awareness = min(1.0, self.market.market_awareness * 1.02)  # 2% growth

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
            training.progress = 1.0 - (training.months_remaining / training.calculate_training_time())

            if training.months_remaining <= 0:
                # Training complete!
                training.status = TrainingStatus.COMPLETED
                quality = training.calculate_quality()

                new_model = LLMModel(
                    name=training.model_name,
                    parameters=training.target_parameters,
                    architecture=training.architecture,
                    quality_score=quality,
                    training_cost=training.total_cost,
                    inference_cost_multiplier=1.0 / (training.data_quality * 0.5 + 0.5)
                )

                self.company.models.append(new_model)
                self.company.active_training = None

    def start_training(self, name: str, params: float, architecture: Architecture,
                      compute_units: int) -> tuple[bool, str]:
        """Start a new training run"""
        if self.company.active_training:
            return False, "Already training a model!"

        if compute_units > self.company.resources.compute_units:
            return False, f"Not enough compute! Have {self.company.resources.compute_units}, need {compute_units}"

        if architecture not in self.company.unlocked_architectures:
            return False, f"Architecture {architecture.value} not unlocked!"

        training = TrainingRun(
            model_name=name,
            target_parameters=params,
            architecture=architecture,
            compute_allocated=compute_units,
            data_quality=self.company.resources.data_quality,
            data_quantity=self.company.resources.data_quantity
        )

        cost = training.calculate_cost()
        if cost > self.company.resources.money:
            return False, f"Not enough money! Training costs ${cost:,.0f}"

        self.company.active_training = training
        return True, f"Started training {name} ({params}B parameters)! Will take {training.calculate_training_time()} months."

    def deploy_model(self, model_name: str) -> tuple[bool, str]:
        """Deploy a model to production"""
        model = next((m for m in self.company.models if m.name == model_name), None)
        if not model:
            return False, f"Model {model_name} not found!"

        # Undeploy old model
        if self.company.deployed_model:
            self.company.deployed_model.is_deployed = False

        model.is_deployed = True
        self.company.deployed_model = model
        return True, f"Deployed {model_name}! Quality: {model.quality_score:.1f}/100"

    def buy_compute(self, units: int) -> tuple[bool, str]:
        """Purchase compute units"""
        cost = units * 2_000_000  # $2M per unit (cluster of H100s)
        if cost > self.company.resources.money:
            return False, f"Not enough money! Need ${cost:,.0f}"

        self.company.resources.money -= cost
        self.company.resources.compute_units += units
        return True, f"Purchased {units} compute units for ${cost:,.0f}"

    def hire_staff(self, researchers: int = 0, engineers: int = 0) -> tuple[bool, str]:
        """Hire researchers and engineers"""
        # Hiring bonus + first month salary
        cost = researchers * 100_000 + engineers * 80_000
        if cost > self.company.resources.money:
            return False, f"Not enough money! Need ${cost:,.0f}"

        self.company.resources.money -= cost
        self.company.resources.researchers += researchers
        self.company.resources.engineers += engineers
        return True, f"Hired {researchers} researchers and {engineers} engineers"

    def improve_data(self, quality_increase: float = 0, quantity_increase: float = 0) -> tuple[bool, str]:
        """Invest in better data"""
        cost = quality_increase * 10_000_000 + quantity_increase * 5_000_000
        if cost > self.company.resources.money:
            return False, f"Not enough money! Need ${cost:,.0f}"

        self.company.resources.money -= cost
        self.company.resources.data_quality += quality_increase
        self.company.resources.data_quantity += quantity_increase
        return True, f"Improved data quality by {quality_increase:.1f}x and quantity by {quantity_increase:.1f}T tokens"

    def unlock_research(self, project_name: str) -> tuple[bool, str]:
        """Unlock a research project"""
        project = next((p for p in self.available_research if p.name == project_name), None)
        if not project:
            return False, f"Research project {project_name} not found!"

        if project.unlocks in self.company.unlocked_architectures:
            return False, f"{project.name} already unlocked!"

        if self.company.resources.researchers < project.required_researchers:
            return False, f"Need {project.required_researchers} researchers (have {self.company.resources.researchers})"

        if self.company.research_points < project.cost:
            return False, f"Need {project.cost} research points (have {self.company.research_points:.1f})"

        self.company.research_points -= project.cost
        self.company.unlocked_architectures.append(project.unlocks)
        return True, f"Unlocked {project.name}! Can now train {project.unlocks.value} models."

    def get_status(self) -> str:
        """Get current game status"""
        lines = [
            f"\n{'='*60}",
            f"  {self.company.name} - Month {self.current_month}",
            f"{'='*60}",
            f"\n💰 FINANCES:",
            f"  Money: ${self.company.resources.money:,.0f}",
            f"  Monthly Revenue: ${self.company.monthly_revenue:,.0f}",
            f"  Monthly Burn: ${self.company.resources.monthly_burn():,.0f}",
            f"  Valuation: ${self.company.valuation:,.0f}",
            f"\n🖥️  RESOURCES:",
            f"  Compute Units: {self.company.resources.compute_units}",
            f"  Researchers: {self.company.resources.researchers}",
            f"  Engineers: {self.company.resources.engineers}",
            f"  Data Quality: {self.company.resources.data_quality:.1f}x",
            f"  Data Quantity: {self.company.resources.data_quantity:.1f}T tokens",
            f"  Research Points: {self.company.research_points:.1f}",
            f"\n🤖 MODELS:",
        ]

        if not self.company.models:
            lines.append("  No models trained yet")
        else:
            for model in self.company.models:
                status = " [DEPLOYED]" if model.is_deployed else ""
                lines.append(f"  • {model.name}: {model.parameters:.0f}B params, "
                           f"quality {model.quality_score:.1f}/100{status}")

        if self.company.active_training:
            t = self.company.active_training
            lines.extend([
                f"\n⚙️  TRAINING:",
                f"  {t.model_name} ({t.target_parameters:.0f}B parameters)",
                f"  Progress: {t.progress*100:.0f}% ({t.months_remaining} months remaining)",
                f"  Architecture: {t.architecture.value}",
                f"  Compute: {t.compute_allocated} units",
            ])

        lines.extend([
            f"\n👥 USERS:",
            f"  Active Users: {self.company.active_users:,}",
            f"  Total Users: {self.company.total_users:,}",
            f"  Market Awareness: {self.market.market_awareness*100:.1f}%",
            f"\n🔬 RESEARCH:",
        ])

        for arch in self.company.unlocked_architectures:
            lines.append(f"  ✓ {arch.value}")

        lines.append(f"\n{'='*60}\n")

        return "\n".join(lines)


def main():
    """Main game loop"""
    print("\n" + "="*60)
    print("  🤖 LLM STARTUP SIMULATOR 🚀")
    print("="*60)
    print("\nWelcome! You're starting an AI company with $100M in funding.")
    print("Your goal: Build the best LLM and dominate the market!\n")

    company_name = input("Enter your company name: ").strip()
    if not company_name:
        company_name = "AI Dynamics"

    game = Game(company_name)

    print(f"\nWelcome to {company_name}!")
    print("\nStarting resources:")
    print(f"  💰 ${game.company.resources.money:,.0f}")
    print(f"  🖥️  {game.company.resources.compute_units} compute units")
    print(f"  👥 {game.company.resources.researchers} researchers, {game.company.resources.engineers} engineers")
    print("\nFirst, you'll need to buy compute and hire people to train your first model!")

    while not game.game_over:
        print(game.get_status())

        print("ACTIONS:")
        print("  1. Buy compute units ($2M each)")
        print("  2. Hire staff (researchers/engineers)")
        print("  3. Improve data quality/quantity")
        print("  4. Start training a model")
        print("  5. Deploy a model")
        print("  6. Research new architectures")
        print("  7. Advance month")
        print("  8. Quit")

        choice = input("\nWhat do you want to do? ").strip()

        if choice == "1":
            try:
                units = int(input("How many compute units to buy? "))
                success, msg = game.buy_compute(units)
                print(f"\n{msg}")
            except ValueError:
                print("\nInvalid number!")

        elif choice == "2":
            try:
                researchers = int(input("How many researchers to hire? "))
                engineers = int(input("How many engineers to hire? "))
                success, msg = game.hire_staff(researchers, engineers)
                print(f"\n{msg}")
            except ValueError:
                print("\nInvalid number!")

        elif choice == "3":
            try:
                print("\nCurrent data: {:.1f}x quality, {:.1f}T tokens".format(
                    game.company.resources.data_quality,
                    game.company.resources.data_quantity
                ))
                quality = float(input("Quality increase (0.5 = $5M)? "))
                quantity = float(input("Quantity increase in T tokens (1.0 = $5M)? "))
                success, msg = game.improve_data(quality, quantity)
                print(f"\n{msg}")
            except ValueError:
                print("\nInvalid number!")

        elif choice == "4":
            name = input("Model name? ").strip()
            try:
                params = float(input("Parameters in billions (e.g., 7, 70, 175)? "))

                print("\nAvailable architectures:")
                for i, arch in enumerate(game.company.unlocked_architectures, 1):
                    print(f"  {i}. {arch.value}")

                arch_idx = int(input("Choose architecture: ")) - 1
                if 0 <= arch_idx < len(game.company.unlocked_architectures):
                    architecture = game.company.unlocked_architectures[arch_idx]
                else:
                    print("\nInvalid choice!")
                    continue

                compute = int(input(f"Compute units to allocate (have {game.company.resources.compute_units})? "))
                success, msg = game.start_training(name, params, architecture, compute)
                print(f"\n{msg}")
            except ValueError:
                print("\nInvalid input!")

        elif choice == "5":
            if not game.company.models:
                print("\nNo models to deploy yet!")
            else:
                print("\nAvailable models:")
                for i, model in enumerate(game.company.models, 1):
                    print(f"  {i}. {model.name} ({model.parameters:.0f}B, quality {model.quality_score:.1f})")
                try:
                    idx = int(input("Choose model: ")) - 1
                    if 0 <= idx < len(game.company.models):
                        success, msg = game.deploy_model(game.company.models[idx].name)
                        print(f"\n{msg}")
                    else:
                        print("\nInvalid choice!")
                except ValueError:
                    print("\nInvalid input!")

        elif choice == "6":
            print("\nAvailable research:")
            for i, project in enumerate(game.available_research, 1):
                unlocked = "✓" if project.unlocks in game.company.unlocked_architectures else " "
                print(f"  {unlocked} {i}. {project.name}")
                print(f"      {project.description}")
                print(f"      Cost: {project.cost} RP, Requires: {project.required_researchers} researchers")

            try:
                idx = int(input("\nChoose research project: ")) - 1
                if 0 <= idx < len(game.available_research):
                    success, msg = game.unlock_research(game.available_research[idx].name)
                    print(f"\n{msg}")
                else:
                    print("\nInvalid choice!")
            except ValueError:
                print("\nInvalid input!")

        elif choice == "7":
            game.advance_month()
            print("\n📅 Advanced to month", game.current_month)

        elif choice == "8":
            print("\nThanks for playing!")
            break

        else:
            print("\nInvalid choice!")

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
        print(f"  Final valuation: ${game.company.valuation:,.0f}")


if __name__ == "__main__":
    main()
