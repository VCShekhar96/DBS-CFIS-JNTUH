
from database import initialize_database
from mac_security import read_document, write_document


def run_experiment():

    initialize_database()

    print("\n===================================")
    print("     MAC SECURITY EXPERIMENT")
    print("===================================")

    # Test 1
    print("\nTEST 1: Public user reads Public document")
    read_document("public_user", "Public_Report")

    # Test 2
    print("\nTEST 2: Public user reads Confidential document")
    read_document("public_user", "Confidential_Report")

    # Test 3
    print("\nTEST 3: Confidential user reads Secret document")
    read_document("conf_user", "Secret_Report")

    # Test 4
    print("\nTEST 4: Top Secret user reads Secret document")
    read_document("top_secret_user", "Secret_Report")

    # Test 5
    print("\nTEST 5: Secret user writes to Public document")
    write_document(
        "secret_user",
        "Public_Report",
        "Unauthorized update"
    )

    # Test 6
    print("\nTEST 6: Public user writes to Secret document")
    write_document(
        "public_user",
        "Secret_Report",
        "Authorized upward write"
    )

    # Test 7
    print("\nTEST 7: Secret user writes to Secret document")
    write_document(
        "secret_user",
        "Secret_Report",
        "Updated secret information"
    )

    print("\n===================================")
    print("       TESTING COMPLETED")
    print("===================================")


if __name__ == "__main__":
    run_experiment()
