# CSCI3230 / ESTR3108 2026-27 First Term Assignment 4
#
# I declare that the assignment here submitted is original except for source
# material explicitly acknowledged, and that the same or closely related material
# has not been previously submitted for another course. I also acknowledge that I
# am aware of University policy and regulations on honesty in academic work, and
# of the disciplinary guidelines and procedures applicable to breaches of such
# policy and regulations, as contained in the following websites.
#
# University Guideline on Academic Honesty:
# http://www.cuhk.edu.hk/policy/academichonesty/
# Faculty of Engineering Guidelines to Academic Honesty:
# http://www.erg.cuhk.edu.hk/erg-intra/upload/documents/ENGG_Discipline.pdf
#
# Student Name: Jiang Huanyun
# Student ID : 1155233165

from collections import deque
from heapq import heappop, heappush
from itertools import count

from grid_world import manhattanHeuristic, nullHeuristic


def _actions(parent, goal):
    """Follow (previous state, incoming action) pairs back to the start."""
    actions = []
    state = goal
    while parent[state] is not None:
        state, action = parent[state]
        actions.append(action)
    actions.reverse()
    return actions


def recursiveDepthFirstSearch(problem):
    visited = set()
    path = []

    def visit(state):
        visited.add(state)
        if problem.isGoalState(state):
            return True
        for child, action, _ in problem.getSuccessors(state):
            if child not in visited:
                path.append(action)
                if visit(child):
                    return True
                path.pop()
        return False

    return path if visit(problem.getStartState()) else []


def depthFirstSearch(problem):
    start = problem.getStartState()
    stack = [(start, None)]
    parent = {}
    while stack:
        state, link = stack.pop()
        if state in parent:
            continue
        parent[state] = link
        if problem.isGoalState(state):
            return _actions(parent, state)
        # Push in reverse so the first legal successor is popped first.
        for child, action, _ in reversed(problem.getSuccessors(state)):
            if child not in parent:
                stack.append((child, (state, action)))
    return []


def breadthFirstSearch(problem):
    start = problem.getStartState()
    queue = deque([start])
    parent = {start: None}
    while queue:
        state = queue.popleft()
        if problem.isGoalState(state):
            return _actions(parent, state)
        for child, action, _ in problem.getSuccessors(state):
            if child not in parent:
                parent[child] = (state, action)
                queue.append(child)
    return []


def _cost_search(problem, heuristic):
    start = problem.getStartState()
    order = count()
    fringe = [(heuristic(start, problem), next(order), 0, start)]
    best = {start: 0}
    parent = {start: None}

    while fringe:
        _, _, cost, state = heappop(fringe)
        if cost != best[state]:
            continue
        if problem.isGoalState(state):
            return _actions(parent, state)
        for child, action, step in problem.getSuccessors(state):
            new_cost = cost + step
            if new_cost < best.get(child, float("inf")):
                best[child] = new_cost
                parent[child] = (state, action)
                priority = new_cost + heuristic(child, problem)
                heappush(fringe, (priority, next(order), new_cost, child))
    return []


def uniformCostSearch(problem):
    return _cost_search(problem, nullHeuristic)


def aStarSearch(problem, heuristic=manhattanHeuristic):
    return _cost_search(problem, heuristic)
