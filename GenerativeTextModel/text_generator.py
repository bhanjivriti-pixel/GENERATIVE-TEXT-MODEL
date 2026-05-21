import wikipedia

while True:

    topic = input("Ask anything: ")

    try:
        # Get summary directly
        info = wikipedia.summary(
            topic,
            sentences=3,
            auto_suggest=False
        )

        print("\nAnswer:\n")
        print(info)

    except wikipedia.exceptions.DisambiguationError as e:

        print("\nToo many results found.")
        print("Try being more specific.")

    except wikipedia.exceptions.PageError:

        print("\nNo information found.")

    except Exception as e:

        print("\nError:", e)