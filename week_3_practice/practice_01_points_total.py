"""Week 3 practice: variables and arithmetic."""


def points_total(starting_points: int, exercises_completed: int, points_per_exercise: int) -> int:
    """Return the starting points plus points earned from completed exercises."""
    # TODO: store the earned points in a variable, then add them to starting_points.
    earned_points = exercises_completed * points_per_exercise
    return starting_points + earned_points
