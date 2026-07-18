def main():
    print("=" * 40)
    print("   AI COURSE READINESS ASSESSMENT (aka. Turing Test)")
    print("=" * 40)

    course = input("Enter the course name: ")
    data = int(input("Rate Data Quality (1-5): "))
    faculty = int(input("Rate Faculty Readiness (1-5): "))
    tech = int(input("Rate Technical Infrastructure (1-5): "))

    score = (data + faculty + tech) / 3

    if score >= 4.0:
        recommendation = "Ready for an AI pilot"
        stars = "***"
    elif score >= 3.0:
        recommendation = "Additional preparation recommended"
        stars = "**"
    else:
        recommendation = "Significant preparation needed"
        stars = "*"

    print(f"Readiness Level: {stars}")

    print()
    print("--- AI Readiness Assessment ---")
    print(f"Course Name: {course}")
    print(f"Readiness Score: {score:.2f}")
    print(f"Recommendation: {recommendation}")


if __name__ == "__main__":
    main()