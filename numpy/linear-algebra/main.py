
import numpy as np




def create_dataset():
    students = np.array([
        "Ali", "Sara", "Reza", "Mina",
        "Amir", "Neda", "Omid", "Tara"
    ])

    subjects = np.array([
        "Math", "Python", "Statistics", "Linear Algebra"
    ])

    # Rows = students, columns = subjects
    scores = np.array([
        [85, 90, 78, 82],
        [92, 88, 95, 90],
        [65, 70, 60, 68],
        [76, 84, 89, 80],
        [48, 55, 52, 45],
        [88, 92, 85, 94],
        [72, 68, 75, 70],
        [95, 91, 96, 93]
    ])

    return students, subjects, scores




def show_dataset_info(students, subjects, scores):
    print("\n DATASET INFORMATION ")

    print(f"Students: {len(students)}")
    print(f"Subjects: {len(subjects)}")
    print(f"Scores shape: {scores.shape}")
    print(f"Scores dimensions: {scores.ndim}")
    print(f"Total scores: {scores.size}")
    print(f"Data type: {scores.dtype}")

    print("\nOriginal scores:")
    print(scores)

    print("\nTransposed scores:")
    print(scores.T)

    print("\nFlattened scores:")
    print(scores.flatten())




def show_statistics(students, subjects, scores):
    print("\n STATISTICAL ANALYSIS ")

    print(f"Overall average: {np.mean(scores):.2f}")
    print(f"Highest score: {np.max(scores)}")
    print(f"Lowest score: {np.min(scores)}")
    print(f"Median: {np.median(scores):.2f}")
    print(f"Standard deviation: {np.std(scores):.2f}")
    print(f"Variance: {np.var(scores):.2f}")

    # Average score per student (each row)
    student_averages = np.mean(scores, axis=1)

    print("\nAverage per student:")

    for student, average in zip(students, student_averages):
        print(f"{student}: {average:.2f}")

    # Average score per subject (each column)
    subject_averages = np.mean(scores, axis=0)

    print("\nAverage per subject:")

    for subject, average in zip(subjects, subject_averages):
        print(f"{subject}: {average:.2f}")

    return student_averages, subject_averages




def calculate_weighted_scores(students, scores):
    print("\n WEIGHTED PERFORMANCE ")

    # Each subject has a different importance
    weights = np.array([0.30, 0.30, 0.20, 0.20])

    # Element-wise multiplication
    weighted_scores = scores * weights

    # Matrix multiplication:
    # Each student's score vector @ subject weights
    final_scores = scores @ weights

    print(f"Subject weights: {weights}")
    print(f"Weighted score matrix:\n{weighted_scores}")

    print("\nFinal weighted scores:")

    for student, score in zip(students, final_scores):
        print(f"{student}: {score:.2f}")

    return final_scores




def show_pass_fail(students, scores, final_scores):
    print("\n PASS / FAIL ANALYSIS ")

    passing_mask = final_scores >= 60

    passing_students = students[passing_mask]
    failing_students = students[~passing_mask]

    print(f"Passing students: {passing_students}")
    print(f"Failing students: {failing_students}")

    print(f"Number of passing students: {np.sum(passing_mask)}")
    print(f"Number of failing students: {np.sum(~passing_mask)}")

    pass_rate = np.mean(passing_mask) * 100

    print(f"Pass rate: {pass_rate:.2f}%")

    # Find all individual scores above 90
    excellent_scores = scores[scores > 90]

    print(f"\nScores above 90: {excellent_scores}")
    print(f"Number of scores above 90: {len(excellent_scores)}")




def show_ranking(students, final_scores):
    print("\n STUDENT RANKING ")

    sorted_indices = np.argsort(final_scores)[::-1]

    for rank, index in enumerate(sorted_indices, start=1):
        print(
            f"{rank}. {students[index]}: "
            f"{final_scores[index]:.2f}"
        )

    print("\nTop 3 students:")

    top_indices = sorted_indices[:3]

    for index in top_indices:
        print(f"{students[index]}: {final_scores[index]:.2f}")



def demonstrate_array_manipulation(scores):
    print("\n ARRAY MANIPULATION ")

    # Reshape
    flattened = scores.flatten()
    reshaped = flattened.reshape(4, 8)

    print(f"Reshaped scores:\n{reshaped}")

    # Unique values
    unique_scores, counts = np.unique(
        scores,
        return_counts=True
    )

    print(f"\nUnique scores: {unique_scores}")
    print(f"Occurrences: {counts}")

    # Where
    result = np.where(scores >= 60, "Pass", "Fail")

    print(f"\nPass/fail matrix:\n{result}")

    # Concatenate
    first_half = scores[:4]
    second_half = scores[4:]

    combined = np.concatenate(
        (first_half, second_half),
        axis=0
    )

    print(f"\nConcatenated shape: {combined.shape}")

    # Stack two groups along a new axis
    stacked = np.stack(
        (scores[:4], scores[4:]),
        axis=0
    )

    print(f"Stacked shape: {stacked.shape}")

    # Split into two groups
    groups = np.split(scores, 2, axis=0)

    print(f"First group shape: {groups[0].shape}")
    print(f"Second group shape: {groups[1].shape}")

    # Insert and delete
    sample = np.array([70, 80, 90])

    inserted = np.insert(sample, 1, 75)
    deleted = np.delete(inserted, 2)

    print(f"\nOriginal sample: {sample}")
    print(f"After insert: {inserted}")
    print(f"After delete: {deleted}")




def demonstrate_linear_algebra():
    print("\n LINEAR ALGEBRA ")

    A = np.array([
        [2, 1],
        [1, 3]
    ])

    B = np.array([
        [4, 2],
        [3, 5]
    ])

    print(f"Matrix A:\n{A}")
    print(f"\nMatrix B:\n{B}")

    # Matrix addition
    print(f"\nA + B:\n{A + B}")

    # Element-wise multiplication
    print(f"\nA * B:\n{A * B}")

    # Matrix multiplication
    print(f"\nA @ B:\n{A @ B}")

    # Transpose
    print(f"\nA transpose:\n{A.T}")

    # Identity matrix
    identity = np.eye(2, dtype=int)

    print(f"\nIdentity matrix:\n{identity}")
    print(f"A @ Identity:\n{A @ identity}")

    # Determinant
    determinant = np.linalg.det(A)

    print(f"\nDeterminant of A: {determinant:.2f}")

    # Inverse
    inverse = np.linalg.inv(A)

    print(f"\nInverse of A:\n{inverse}")

    print(
        f"\nInverse verification: "
        f"{np.allclose(A @ inverse, identity)}"
    )

    # Solve a linear system Ax = b
    b = np.array([5, 7])

    solution = np.linalg.solve(A, b)

    print(f"\nLinear system solution: {solution}")
    print(
        f"Solution verification: "
        f"{np.allclose(A @ solution, b)}"
    )




def main():
    students, subjects, scores = create_dataset()

    show_dataset_info(students, subjects, scores)

    student_averages, subject_averages = show_statistics(
        students,
        subjects,
        scores
    )

    final_scores = calculate_weighted_scores(
        students,
        scores
    )

    show_pass_fail(students, scores, final_scores)

    show_ranking(students, final_scores)

    demonstrate_array_manipulation(scores)

    demonstrate_linear_algebra()


if __name__ == "__main__":
    main()
