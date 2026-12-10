# A* Path Planning on a Weighted Graph

A Python implementation of the A* search algorithm that finds the lowest-cost path between two nodes of an undirected weighted graph. It uses only the standard library.

## How it works

- **Start node:** node `1`
- **Goal node:** the node with the largest ID
- **Heuristic:** Euclidean distance to the goal. The path is guaranteed to be optimal when every edge cost is at least the straight-line distance between its two nodes.

## Input files

Place both files in the directory you run the script from. Lines starting with `#` are ignored.

`nodes.csv`

```
# ID, x, y
```

Extra columns are ignored.

`edges.csv`

```
# ID1, ID2, cost
```

## Usage

```bash
python astar_search.py
```

## Output

The node IDs of the path are written to `path.csv` as a single row. If no path exists, the file contains only `1`.
