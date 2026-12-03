
import cv2
import numpy as np

# Load the given directed graph image
image = cv2.imread(r"D:\python\graph.png.jpg")

if image is None:
    raise FileNotFoundError("graph.png not found in the project folder")

# Display original graph
cv2.imshow("Input Directed Graph", image)

# Vertices in the graph
vertices = [0, 1, 2, 3]

# Weighted adjacency matrix
# Rows = source vertices
# Columns = destination vertices
adj = np.array([
    [0, 10, 3, 2],
    [0,  0, 0, 7],
    [0,  0, 0, 6],
    [0,  0, 0, 0]
])

# Print the weighted adjacency matrix
print("Vertices:", vertices)
print("\nWeighted Adjacency Matrix:")
print(adj)

# Display matrix with row and column labels
cell = 90
n = len(vertices)

matrix_image = np.ones(
    (n * cell + 50, n * cell + 50, 3),
    dtype=np.uint8
) * 255

# Column labels
for j, vertex in enumerate(vertices):
    cv2.putText(
        matrix_image, str(vertex),
        (50 + j * cell + 30, 30),
        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 0, 0), 2
    )

# Row labels and matrix values
for i, vertex in enumerate(vertices):
    cv2.putText(
        matrix_image, str(vertex),
        (10, 50 + i * cell + 40),
        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 0, 0), 2
    )

    for j in range(n):
        x = 50 + j * cell + 30
        y = 50 + i * cell + 40

        cv2.putText(
            matrix_image, str(adj[i, j]),
            (x, y),
            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 0), 2
        )

cv2.imshow("Weighted Adjacency Matrix", matrix_image)
cv2.waitKey(0)
cv2.destroyAllWindows()
