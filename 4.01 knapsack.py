
def knapsack(weights, values, capacity):

    n = len(weights)

    # Create DP table
    dp = [[0 for x in range(capacity + 1)]
          for y in range(n + 1)]

    # Fill the DP table
    for i in range(1, n + 1):
        for w in range(1, capacity + 1):

            # Check if item can fit
            if weights[i - 1] <= w:

                # Include the item
                include = values[i - 1] + dp[i - 1][w - weights[i - 1]]

                # Exclude the item
                exclude = dp[i - 1][w]

                # Choose maximum value
                dp[i][w] = max(include, exclude)

            else:
                dp[i][w] = dp[i - 1][w]

    return dp[n][capacity]


# Main program
weights = [1, 3, 4]
values = [10, 40, 50]
capacity = 7

result = knapsack(weights, values, capacity)

print("Maximum value:", result)
