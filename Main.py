
# IT Support AI Agent
# Version 2.0

def welcome_user():
    print("\n" + "=" * 45)
    print("       IT SUPPORT AI ASSISTANT")
    print("=" * 45)
    print("Welcome! How can I help you today?")


def password_reset():
    print("\nPASSWORD RESET SUPPORT")
    print("1. Visit your organization's password portal.")
    print("2. Select Forgot Password.")
    print("3. Verify your identity.")
    print("4. Follow the reset instructions.")
    print("Contact IT support if you cannot access your account.")


def software_installation():
    print("\nSOFTWARE INSTALLATION SUPPORT")
    print("1. Identify the software you need.")
    print("2. Check your organization's approval policy.")
    print("3. Submit an installation request to IT.")
    print("4. Wait for approval before installation.")


def hardware_troubleshooting():
    print("\nHARDWARE TROUBLESHOOTING")
    print("1. Check the power connection.")
    print("2. Restart your device.")
    print("3. Check cables and connected devices.")
    print("4. Contact IT support if the issue continues.")


def main():
    while True:
        welcome_user()

        print("\n1. Password Reset")
        print("2. Software Installation")
        print("3. Hardware Troubleshooting")
        print("4. Exit")

        choice = input("\nEnter your choice (1-4): ")

        if choice == "1":
            password_reset()

        elif choice == "2":
            software_installation()

        elif choice == "3":
            hardware_troubleshooting()

        elif choice == "4":
            print("\nThank you for using IT Support AI Assistant!")
            break

        else:
            print("\nInvalid choice. Please select 1, 2, 3 or 4.")


if __name__ == "__main__":
    main()
    
