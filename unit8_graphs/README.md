# Unit 8 Discussion: Breadth-First Search (BFS)

## Overview

This assignment explored graph traversal using Breadth-First Search (BFS). A graph was represented using an adjacency list, and BFS was implemented to traverse nodes level by level using a queue.

## Learning Objectives

- Represented graphs using adjacency lists
- Implemented Breadth-First Search (BFS)
- Utilized queues in graph traversal
- Analyzed graph traversal behavior
- Demonstrated graph modifications and edge cases

## Requirements Completed

### Graph Creation

A graph containing six nodes was created using an adjacency list. The graph represented a movie recommendation network where each node represented a movie and edges represented recommendation relationships between similar movies.

### BFS Traversal

Breadth-First Search was implemented using a queue to visit nodes level by level. Beginning at MovieA, the traversal order was:

```text
MovieA → MovieB → MovieC → MovieD → MovieE → MovieF