
import numpy as np


def show_unique_scores(scores):
    """Display unique scores and their frequencies."""
    print("\n--- 1. Unique Scores and Frequencies ---")

    unique_scores, counts = np.unique(
        scores,
        return_counts=True
    )

    for score, count in zip(unique_scores, counts):
        print(f"Score: {score:>3} | Students: {count}")


def show_passing_students(students, scores):
    """Display students who passed (score >= 60)."""
    print("\n--- 2. Passing Students ---")

    passing_indices = np.where(scores >= 60)[0]

    for index in passing_indices:
        print(
            f"{students[index]}: {scores[index]} "
            f"(original index: {index})"
        )


def show_student_ranking(students, scores):
    """Rank students by score in descending order."""
    print("\n--- 3. Student Ranking ---")

    sorted_indices = np.argsort(scores)[::-1]

    for rank, index in enumerate(sorted_indices, start=1):
        print(
            f"{rank:>2}. {students[index]:<5} "
            f"| Score: {scores[index]}"
        )


def show_highest_performers(students, scores):
    """Find all students with the highest score."""
    print("\n--- 4. Highest Performers ---")

    highest_score = np.max(scores)
    highest_indices = np.where(scores == highest_score)[0]

    for index in highest_indices:
        print(f"{students[index]}: {scores[index]}")


def split_dataset(students, scores):
    """Split students and scores into two equal groups."""
    print("\n--- 5. Split Dataset ---")

    student_groups = np.split(students, 2)
    score_groups = np.split(scores, 2)

    for i, (student_group, score_group) in enumerate(
        zip(student_groups, score_groups),
        start=1
    ):
        print(f"\nGroup {i}:")

        for student, score in zip(student_group, score_group):
            print(f"{student}: {score}")

    return score_groups


def recombine_scores(score_groups):
    """Combine the split score arrays into one array."""
    print("\n--- 6. Recombine Score Groups ---")

    combined_scores = np.concatenate(score_groups)

    print(f"Combined scores: {combined_scores}")
    print(f"Shape: {combined_scores.shape}")

    return combined_scores


def replace_failing_scores(scores):
    """Replace scores below 60 with zero."""
    print("\n--- 7. Replace Failing Scores ---")

    updated_scores = np.where(scores >= 60, scores, 0)

    print(f"Original scores: {scores}")
    print(f"Updated scores:  {updated_scores}")


def main():
    students = np.array([
        "Ali", "Sara", "Reza", "Mina",
        "Amir", "Neda", "Omid", "Tara"
    ])

    scores = np.array([
        75, 92, 65, 92,
        48, 85, 75, 55
    ])

    show_unique_scores(scores)
    show_passing_students(students, scores)
    show_student_ranking(students, scores)
    show_highest_performers(students, scores)

    score_groups = split_dataset(students, scores)
    recombine_scores(score_groups)

    replace_failing_scores(scores)


if __name__ == "__main__":
    main()
