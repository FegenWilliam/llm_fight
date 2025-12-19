# LLM Startup Simulator

A game where you build an AI empire from scratch! Manage compute resources, train cutting-edge LLMs, acquire users, and compete to dominate the AI market.

## How to Play

```bash
python3 llm_fight.py
```

## Game Concept

You start with **$100M in funding** and the dream of building the next great AI company. Unlike the real world where you'd compete with OpenAI, Anthropic, and Google, you're pioneering this space - there's no existing competition (yet!).

Your goal is to:
- Build and train powerful LLMs
- Acquire millions of users
- Generate sustainable revenue
- Unlock cutting-edge research
- Avoid bankruptcy!

## Core Mechanics

### Resources

**Money ($)**: Your lifeblood. Used to buy compute, hire staff, and improve data.

**Compute Units**: GPU/TPU clusters needed for training and inference
- Cost: $2M per unit (one-time purchase)
- Monthly operational cost: $100k per unit
- More compute = faster training

**Researchers**: Enable research breakthroughs
- Cost: $100k to hire (bonus) + $50k/month salary
- Generate research points: 0.5 points per researcher per month

**Engineers**: Build and maintain infrastructure
- Cost: $80k to hire + $40k/month salary

**Data Quality**: Multiplier for model quality (starts at 1.0x)
- Higher quality = better models
- Cost: $10M per 1.0x increase

**Data Quantity**: Training corpus size in trillion tokens (starts at 1T)
- More data = better models
- Cost: $5M per 1T tokens

### Training Models

The core gameplay loop:

1. **Buy compute** - You need GPUs to train
2. **Hire staff** - Researchers unlock better architectures
3. **Start training** - Choose model size and architecture
4. **Wait** - Training takes time based on size and compute
5. **Deploy** - Ship your model to users
6. **Grow** - Better models attract more users

**Model Parameters**: How big your model is (in billions)
- Smaller models (7B-13B): Fast to train, lower quality
- Medium models (70B-175B): Balanced performance
- Large models (500B-1T+): Expensive but powerful

**Training Time**: Calculated based on:
- Model size (larger = longer)
- Compute allocated (more = faster)
- Formula: `sqrt(params) * 2 / (compute/10)` months

**Model Quality**: 0-100 score based on:
- Size (larger = better, logarithmic scaling)
- Architecture (better archs = quality multipliers)
- Data quality and quantity
- Compute allocated
- Random factor (0.8x-1.2x for research luck)

### Architectures

**Transformer** (default)
- Basic architecture, 1.0x quality multiplier
- Available from the start

**Improved Transformer** (research)
- Optimized efficiency, 1.2x quality multiplier
- Requires: 5 researchers, 50 research points

**Mixture of Experts** (research)
- Sparse architecture, 1.4x quality multiplier
- Requires: 15 researchers, 150 research points

**Next-Gen Architecture** (research)
- Revolutionary breakthrough, 1.8x quality multiplier
- Requires: 30 researchers, 500 research points

### Market & Users

**User Growth**: Based on model quality
- Better models = faster growth
- Growth rate: quality_score * 10% monthly (if perfect quality)
- Market awareness grows 2% per month

**Revenue**: Freemium model
- 5% of active users pay $20/month
- Monthly revenue = active_users * 0.05 * $20

**Inference Costs**: Serving users isn't free!
- Cost scales with model size and user count
- Formula: `(params * $10k) * (users / 1M) * inference_multiplier`
- Better data quality reduces inference costs

### Economics

**Monthly Burn Rate**:
- Compute: $100k per unit
- Researchers: $50k each
- Engineers: $40k each
- Inference costs (if deployed)

**Net Income**: Revenue - Burn Rate - Inference Costs

**Game Over**: When money drops below $0 (bankruptcy!)

## Strategy Tips

### Early Game (Months 1-6)
1. Buy 10-20 compute units ($20-40M)
2. Hire 5-10 researchers to start research
3. Train a small model (7-13B) to get users quickly
4. Deploy and start generating revenue

### Mid Game (Months 6-24)
1. Invest in data quality (aim for 2-3x)
2. Unlock Improved Transformer or MoE
3. Train a larger model (70-175B)
4. Scale user base to 1M+

### Late Game (Months 24+)
1. Unlock Next-Gen Architecture
2. Train frontier models (500B-1T+ params)
3. Achieve 10M+ users
4. Become profitable (revenue > costs)

### Pro Tips

- **Don't over-invest in compute early** - Training a small model doesn't need 50 compute units
- **Balance quality and speed** - A good model shipped quickly beats a perfect model shipped late
- **Watch your burn rate** - It's easy to hire too many people and run out of money
- **Data quality matters** - A 7B model with 3x data can beat a 70B model with 1x data
- **Research early** - It takes time to accumulate research points
- **Inference costs scale** - A 1T parameter model serving 10M users is VERY expensive

## Game Mechanics (Technical)

### Quality Formula
```python
size_factor = log10(params + 1) * 10
arch_factor = {Transformer: 1.0, Improved: 1.2, MoE: 1.4, NextGen: 1.8}
data_factor = (data_quality * log10(data_quantity + 1)) / 2
compute_factor = min(2.0, compute_units / 20)

quality = size_factor * arch_factor * data_factor * compute_factor * random(0.8-1.2)
```

### User Growth Formula
```python
available_market = 1B * market_awareness
remaining = available_market - current_users

growth_rate = quality_score / 100 * 0.1
organic = current_users * growth_rate
new_users = remaining * growth_rate * 0.01

total_growth = organic + new_users
```

## Future Features (Not Yet Implemented)

- Competitors entering the market
- Random events (breakthroughs, scandals, regulation)
- Multiple funding rounds (Series B, C, IPO)
- Different business models (enterprise, API, etc.)
- Model safety/alignment concerns
- Talent poaching and attrition
- Hardware improvements over time
- Open source vs closed source strategy

## Credits

Built with insights from real LLM development! The costs, timelines, and scaling factors are inspired by public information about GPT, Claude, Gemini, and other frontier models.

Have fun building your AI empire!
