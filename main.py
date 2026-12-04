"""
Smart Hall Booking System
Greedy Activity Selection Algorithm
"""


def get_booking_requests():
    bookings = []
    try:
        count = int(input("Enter number of booking requests: "))
        if count < 0:
            print("Error: number of requests cannot be negative.")
            return None

        for i in range(count):
            print(f"\nBooking #{i + 1}")
            name = input("Activity/person name: ").strip() or f"Booking {i + 1}"
            start = int(input("Start time (0-23): "))
            finish = int(input("Finish time (1-24): "))

            if not (0 <= start <= 23 and 1 <= finish <= 24):
                print("Error: start must be 0-23 and finish must be 1-24.")
                return None
            if start >= finish:
                print("Error: finish time must be later than start time.")
                return None

            bookings.append({"name": name, "start": start, "finish": finish})

    except ValueError:
        print("Error: please enter whole numbers for the count and times.")
        return None

    return bookings


def activity_selection(bookings):
    """Return the maximum-size set of non-overlapping bookings."""
    sorted_bookings = sorted(
        bookings,
        key=lambda booking: (booking["finish"], booking["start"])
    )

    selected = []
    last_finish = -1

    for booking in sorted_bookings:
        if booking["start"] >= last_finish:
            selected.append(booking)
            last_finish = booking["finish"]

    return selected


def display_results(all_bookings, selected_bookings):
    print("\n" + "=" * 48)
    print("                 BOOKING RESULTS")
    print("=" * 48)

    print("\nAccepted bookings:")
    if selected_bookings:
        for i, booking in enumerate(selected_bookings, start=1):
            print(
                f"{i}. {booking['name']} "
                f"({booking['start']:02d}:00 - {booking['finish']:02d}:00)"
            )
    else:
        print("None")

    rejected = [b for b in all_bookings if b not in selected_bookings]
    print("\nRejected bookings:")
    if rejected:
        for booking in rejected:
            print(
                f"- {booking['name']} "
                f"({booking['start']:02d}:00 - {booking['finish']:02d}:00)"
            )
    else:
        print("None")

    print("\nSummary:")
    print(f"Total requests   : {len(all_bookings)}")
    print(f"Accepted requests: {len(selected_bookings)}")
    print(f"Rejected requests: {len(rejected)}")
    print("=" * 48)


def main():
    print("=" * 48)
    print("             SMART HALL BOOKING")
    print("          Activity Selection Algorithm")
    print("=" * 48)

    bookings = get_booking_requests()
    if bookings is None:
        return

    selected = activity_selection(bookings)
    display_results(bookings, selected)


if __name__ == "__main__":
    main()
