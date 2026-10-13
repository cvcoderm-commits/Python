print("\n\n\t\t\tWelcome to the Keka Shastri Arts College Chatbot!")
while True:
    user_input = input("\nYou: ").lower()
    if user_input in ["exit", "quit", "bye"]:
        print("Chatbot: Thank you for chatting! Have a great day!")
        break

    elif "courses" in user_input or "programs" in user_input:
        print("Chatbot: Keka Shastri Arts College offers the following programs:")
        print(" - Bachelor of Arts (BA) with majors in Literature, History, Political Science, Sociology, and Economics.")
        print(" - Master of Arts (MA) in Literature, History, and Sociology.")
        print(" - Certificate and diploma programs in languages, fine arts, and cultural studies.")

    elif "location" in user_input or "address" in user_input:
        print("Chatbot: The college is located at:")
        print("Keka Shastri Arts College, Main Campus, Shastri Nagar, Ahmedabad, Gujarat - 380013.")

    elif "facilities" in user_input:
        print("Chatbot: The college offers a wide range of facilities:")
        print(" - A well-stocked library with digital resources.")
        print(" - Computer labs with high-speed internet.")
        print(" - Seminar and conference halls.")
        print(" - Cafeteria with affordable meals.")
        print(" - Sports grounds and a dedicated cultural center.")

    elif "admission" in user_input or "admissions" in user_input:
        print("Chatbot: Admissions are open for undergraduate and postgraduate programs.")
        print("Visit the official college website or the admissions office for application forms and deadlines.")
        print("Eligibility criteria:")
        print(" - For BA: Completion of 10+2 (any stream).")
        print(" - For MA: A bachelor's degree in a related field.")
        print("Scholarships are available for meritorious and economically disadvantaged students.")

    elif "contact" in user_input or "phone" in user_input:
        print("Chatbot: You can contact the college at:")
        print(" - Phone: +91-79-12345678")
        print(" - Email: info@kekashastriartscollege.edu.in")
        print(" - Website: www.kekashastriartscollege.edu.in")

    elif "events" in user_input or "festivals" in user_input:
        print("Chatbot: The college organizes various events, including:")
        print(" - Annual Cultural Festival: Showcasing student talent.")
        print(" - Guest Lectures and Workshops: By eminent scholars and professionals.")
        print(" - Sports Week: Includes cricket, volleyball, and chess tournaments.")
        print(" - Social Awareness Drives: Focusing on sustainability and community development.")

    elif "library" in user_input:
        print("Chatbot: The library has a collection of over 30,000 books, journals, and digital resources.")
        print("Students can access e-books, research papers, and audio-visual materials.")
        print("Library hours: Monday to Saturday, 9:00 AM to 6:00 PM.")

    elif "scholarships" in user_input:
        print("Chatbot: The college provides several scholarships:")
        print(" - Merit-based scholarships for top-performing students.")
        print(" - Need-based scholarships for economically disadvantaged students.")
        print(" - Special grants for students excelling in sports and cultural activities.")
        print("Application forms are available at the administration office.")

    elif "hostel" in user_input or "accommodation" in user_input:
        print("Chatbot: The college offers hostel facilities for both male and female students.")
        print("Hostel amenities include:")
        print(" - Fully furnished rooms.")
        print(" - Wi-Fi connectivity.")
        print(" - Mess providing healthy meals.")
        print(" - 24/7 security and medical assistance.")
        print("Hostel fee details are available on the college website.")

    elif "placements" in user_input:
        print("Chatbot: The college has a dedicated placement cell that assists students in securing jobs.")
        print("Top recruiters include publishing houses, NGOs, and government organizations.")
        print("Workshops on resume building, interview preparation, and skill development are regularly conducted.")

    elif "sports" in user_input or "extracurricular" in user_input:
        print("Chatbot: The college actively promotes sports and extracurricular activities:")
        print(" - Facilities for cricket, volleyball, and badminton.")
        print(" - Clubs for drama, debating, photography, and fine arts.")
        print(" - Regular intercollegiate competitions and cultural events.")
    
    elif "hi" in user_input or "hello" in user_input or "hey" in user_input:
        if user_input=="hey":
            print("Chatbot: Hello ! How can I help you ?")
        else:
            print("Chatbot :",user_input.title(),"! How can I help you ?")
    else:
        print("Chatbot: I'm sorry, I don't have information on that. Please contact the college administration for further assistance.")
