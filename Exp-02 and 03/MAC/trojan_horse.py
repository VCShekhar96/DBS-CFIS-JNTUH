
from database import initialize_database
from mac_security import read_document, write_document


def trojan_simulation():

    print("\n====================================")
    print(" TROJAN HORSE SIMULATION")
    print("====================================")

    initialize_database()

    username = "secret_user"

    print("\nStep 1: Trojan attempts to read Secret data.")

    secret_data = read_document(
        username,
        "Secret_Report"
    )

    print("\nStep 2: Trojan attempts to copy Secret data")
    print("into a Public document.")

    if secret_data is not None:

        result = write_document(
            username,
            "Public_Report",
            secret_data
        )

        if result:
            print("WARNING: Information transfer succeeded.")
        else:
            print("SUCCESS: MAC prevented information leakage.")

    print("\n====================================")
    print(" TROJAN SIMULATION COMPLETED")
    print("====================================")


if __name__ == "__main__":
    trojan_simulation()
