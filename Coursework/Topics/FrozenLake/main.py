
import gymnasium as gym
from gymnasium.envs.toy_text.frozen_lake import generate_random_map
import numpy as np
import random
import matplotlib.pyplot as plt

# SELECT AN ACTION

def choose_action(state, epsilon):
    # Exploration: choose a random action
    if random.random() < epsilon:
        return env.action_space.sample()
    # Exploitation: choose the best known action
    else:
        return np.argmax(q_table[state])

# UPDATE THE Q-TABLE
def update_q_table(state, action, reward,
                   next_state, terminated):

    # What the agent currently believes
    current_q = q_table[state, action]
    # Estimate the best future reward
    if terminated:
        future_q = 0
    else:
        future_q = np.max(q_table[next_state])
    # Calculate the target Q-value
    target = reward + GAMMA * future_q
    # Calculate the prediction error
    error = target - current_q
    # Adjust the current Q-value
    new_q = current_q + LEARNING_RATE * error
    # Store the updated value
    q_table[state, action] = new_q



# HYPERPARAMETERS
LEARNING_RATE = 0.1
GAMMA = 0.95
EPSILON = 1.0
EPSILON_DECAY = 0.9999
MIN_EPSILON = 0.01
EPISODES = 50000
REPORT_INTERVAL = max(1, EPISODES//5)
MAP_NAME = "4x4"
GRID = 4
IS_SLIPPERY = False

# CREATE THE ENVIRONMENT
env = gym.make(
    "FrozenLake-v1",
    desc = generate_random_map(size=GRID, p=.8),
    is_slippery=IS_SLIPPERY
)
obs, info = env.reset(seed=42)

num_states = env.observation_space.n
num_actions = env.action_space.n
print("Number of states:", num_states)
print("Number of actions:", num_actions)

# INITIALIZE THE Q-TABLE
q_table = np.zeros((num_states, num_actions))
print("Initial Q-table:")
print(q_table)

# POLICY
episode_rewards = []
for episode in range(EPISODES):
    state, info = env.reset()
    done = False
    total_reward = 0
    while not done:
        # Select an action
        action = choose_action(state, EPSILON)
        # Perform the action
        next_state, reward, terminated, truncated, info = env.step(action)
        # Learn from the experience
        update_q_table(
            state,
            action,
            reward,
            next_state,
            terminated
        )
        # Move to the next state
        state = next_state
        # Track rewards
        total_reward += reward
        # Check whether the episode is over
        done = terminated or truncated
    episode_rewards.append(total_reward)

    # DECAY EPSILON
    EPSILON = max(
        MIN_EPSILON,
        EPSILON * EPSILON_DECAY
    )
    # Display training progress
    if (episode + 1) % REPORT_INTERVAL == 0:
        success_rate = np.mean(episode_rewards[-REPORT_INTERVAL:])
        print(
            f"Episode: {episode + 1} | "
            f"Epsilon: {EPSILON:.3f} | "
            f"Success Rate: {success_rate:.1%}"
        )
env.close()

# DISPLAY THE TRAINED Q-TABLE

np.set_printoptions(precision=3, suppress=True)
print("\nTrained Q-table:")
print(q_table)

# DISPLAY THE LEARNED POLICY
policy = np.argmax(q_table, axis=1)
lake_map = env.unwrapped.desc
print("\nLearned Policy:")
print(policy.reshape(lake_map.shape))
directions = ["←", "↓", "→", "↑"]
policy_arrows = []
for state in range(num_states):
    tile = lake_map.flat[state].decode("utf-8")
    if tile == "G":
        policy_arrows.append("G")
    elif tile == "H":
        policy_arrows.append("H")
    else:
        policy_arrows.append(directions[policy[state]])
print("\nPolicy Visualization:")
print(np.array(policy_arrows).reshape(lake_map.shape))

# GRAPH TRAINING PERFORMANCE

window = 100
average_rewards = np.convolve(
    episode_rewards,
    np.ones(window) / window,
    mode="valid"
)
plt.figure(figsize=(10, 5))
plt.plot(
    range(window, EPISODES + 1),
    average_rewards,
    label="Average Reward"
)
plt.title("FrozenLake Q-Learning Performance")
plt.xlabel("Episode")
plt.ylabel("Success Rate")
plt.ylim(0, 1.05)
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()


# EVALUATE THE TRAINED AGENT

test_env = gym.make(
    "FrozenLake-v1",
    desc = generate_random_map(size=GRID, p=.8),
    is_slippery=IS_SLIPPERY
)
TEST_EPISODES = 100
successful_episodes = 0
for episode in range(TEST_EPISODES):
    state, info = test_env.reset()
    done = False
    total_reward = 0
    while not done:
        # Exploitation only - no exploration
        action = np.argmax(q_table[state])
        state, reward, terminated, truncated, info = test_env.step(action)
        total_reward += reward
        done = terminated or truncated
    successful_episodes += total_reward
test_env.close()
success_rate = successful_episodes / TEST_EPISODES
print(f"\nFinal Success Rate: {success_rate:.1%}")

# WATCH THE TRAINED AGENT

render_env = gym.make(
    "FrozenLake-v1",
    desc = generate_random_map(size=GRID, p=.8),
    is_slippery=IS_SLIPPERY,
    render_mode="human"
)
state, info = render_env.reset()
done = False
total_reward = 0
while not done:
    action = np.argmax(q_table[state])
    state, reward, terminated, truncated, info = render_env.step(action)
    total_reward += reward
    done = terminated or truncated
print("Final Reward:", total_reward)
render_env.close()