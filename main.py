"""
Bio100 + CS Project — Main Menu
Connects introductory biology concepts to Python programming.
"""


def print_banner():
    print("\n" + "=" * 50)
    print("       BIO100 x COMPUTER SCIENCE PROJECT")
    print("=" * 50)
    print("  Visualizing biology concepts with Python\n")


def main():
    print_banner()

    options = {
        "1": ("Cell Division Simulator",
              "Animates mitosis stages (Interphase → Cytokinesis)"),
        "2": ("Protein Folding Visualizer",
              "2D amino acid chain colored by hydrophobicity"),
        "3": ("Osmosis / Diffusion Simulator",
              "Particles crossing a semi-permeable membrane"),
        "4": ("Central Dogma Simulator",
              "DNA → mRNA (Transcription) → Protein (Translation)"),
        "5": ("Meiosis vs. Mitosis",
              "Animated comparison — crossing over, independent assortment, 4 gametes"),
        "q": ("Quit", ""),
    }

    while True:
        print("Choose a simulation:\n")
        for key, (name, desc) in options.items():
            if key == "q":
                print(f"  [{key}] Quit")
            else:
                print(f"  [{key}] {name}")
                print(f"       {desc}")
        print()

        choice = input("Enter choice: ").strip().lower()

        if choice == "1":
            print("\nLaunching Cell Division Simulator...")
            from cell_division import run
            run()
        elif choice == "2":
            print("\nLaunching Protein Folding Visualizer...")
            from protein_folding import run_interactive
            run_interactive()
        elif choice == "3":
            print("\nLaunching Osmosis / Diffusion Simulator...")
            from osmosis_diffusion import run
            run()
        elif choice == "4":
            print("\nLaunching Central Dogma Simulator...")
            from central_dogma import run
            run()
        elif choice == "5":
            print("\nLaunching Meiosis vs. Mitosis Animator...")
            from meiosis_mitosis import run
            run()
        elif choice == "q":
            print("\nGoodbye!\n")
            break
        else:
            print("  Invalid choice. Please enter 1, 2, 3, or q.\n")


if __name__ == "__main__":
    main()
