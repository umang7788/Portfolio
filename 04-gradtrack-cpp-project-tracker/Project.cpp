#include <iostream>
#include <string>
#include <cctype> // Required for isdigit and tolower
#include <stack>  // Use stack standard template library

// To avoid writing std:: repetitively
using namespace std;

// Structure to represent milestone
struct Milestone {
    string description;
    Milestone(string desc = "") : description(desc) {}
    void display() const {
        cout << description;
    }
};

// Structure to represent a Project record
struct Project {
    string projectID;
    string studentName;
    string supervisor;
    string topic;
    string dateSubmitted;
    Milestone* milestones[5];
    int milestoneCount;
    string status;

    Project(string id = "", string sName = "", string sup = "", string top = "",
            string date = "", string stat = "") //Constructor to initialise each variable for project details
        : projectID(id), studentName(sName), supervisor(sup), topic(top),
          dateSubmitted(date), status(stat), milestoneCount(0) { //Set the variable to the respective data variables in the struct
        for (int i = 0; i < 5; ++i) {
            milestones[i] = NULL; //Initially, the stack is empty
        }
    }

    ~Project() { //Destructor to destroy the object and deallocate memory
        for (int i = 0; i < milestoneCount; ++i) {
            if (milestones[i] != NULL) {
                delete milestones[i]; //Deallocate the memory for milestones
                milestones[i] = NULL; //Set the milestones to null
            }
        }
    }

    Project(const Project& other) //Copy constructor of Project 
        : projectID(other.projectID), studentName(other.studentName),
          supervisor(other.supervisor), topic(other.topic),
          dateSubmitted(other.dateSubmitted), status(other.status),
          milestoneCount(other.milestoneCount) {
        for (int i = 0; i < 5; ++i) {
            milestones[i] = NULL; //Initialise all the milestones pointer to NULL before deep copy
        }
        for (int i = 0; i < other.milestoneCount; ++i) {
            if (other.milestones[i] != NULL) {
                milestones[i] = new Milestone(*(other.milestones[i])); //Perform deep copy for each milestone
            }
        }
    }

    Project& operator=(const Project& other) { //Overloading the assignment operator
        if (this == &other) return *this;

        for (int i = 0; i < milestoneCount; ++i) {
            if (milestones[i] != NULL) {
                delete milestones[i];
                milestones[i] = NULL; //Set to NULL to avoid dangling pointers
            }
        }
		//Copy member variables from the other object to the current object
        projectID = other.projectID;
        studentName = other.studentName;
        supervisor = other.supervisor;
        topic = other.topic;
        dateSubmitted = other.dateSubmitted;
        status = other.status;
        milestoneCount = other.milestoneCount;

		//Perform the deep copy for milestones from the other object to the current object
        for (int i = 0; i < other.milestoneCount; ++i) {
            if (other.milestones[i] != NULL) {
                milestones[i] = new Milestone(*(other.milestones[i])); //Create new milestone on heap
            } else {
                milestones[i] = NULL; //Ensure that the corresponding milestone pointer is NULL if the source is also NULL
            }
        }
        return *this; //Return a reference to the current object
    }

    void displayProject() const { //Function to display Project Details
        cout << "Project ID: " << projectID << endl;
        cout << "Student Name: " << studentName << endl;
        cout << "Supervisor: " << supervisor << endl;
        cout << "Topic: " << topic << endl;
        cout << "Date Submitted: " << dateSubmitted << endl;
        cout << "Milestones: ";
        if (milestoneCount == 0) {
            cout << "No milestones" << endl;
        } else {
            for (int i = 0; i < milestoneCount; ++i) {
                cout << (i + 1) << ". ";
                milestones[i]->display();
                if (i < milestoneCount - 1) {
                    cout << ", ";
                }
            }
            cout << endl;
        }
        cout << "Status: " << status << endl;
    }
};

// Node structure for the Linked List of project
struct Node {
    Project data;
    Node* next;
    Node(const Project& p) : data(p), next(NULL) {}
};

// Linked List class to manage Project records
class LinkedList {
private:
    Node* head;

    void clearInputBuffer() { //Function to remove any whitespace in the input
        cin.ignore(9999, '\n');
    }

    string toLowerString(const string& str) const { //Function to return a string in lowercase form
        string lowerStr = str;
        for (char &c : lowerStr) {
            c = tolower(c);
        }
        return lowerStr;
    }

    void bubbleSortByProjectID(Project** projectsArray, int n) { //Function for bubble sorting each data by Project ID
        for (int i = 0; i < n - 1; ++i) {
            for (int j = 0; j < n - i - 1; ++j) {
                if (projectsArray[j]->projectID > projectsArray[j+1]->projectID) {
                    Project* temp = projectsArray[j];
                    projectsArray[j] = projectsArray[j+1];
                    projectsArray[j+1] = temp;
                }
            }
        }
    }

    void bubbleSortBySupervisor(Project** projectsArray, int n) { //Function for bubble sorting each data by Supervisor
        for (int i = 0; i < n - 1; ++i) {
            for (int j = 0; j < n - i - 1; ++j) {
                if (toLowerString(projectsArray[j]->supervisor) > toLowerString(projectsArray[j+1]->supervisor)) {
                    Project* temp = projectsArray[j];
                    projectsArray[j] = projectsArray[j+1];
                    projectsArray[j+1] = temp;
                }
            }
        }
    }

    int getStatusOrder(const string& status) const { //Gets the status result
        if (status == "Completed") return 1;
        if (status == "In Progress") return 2;
        if (status == "Overdue") return 3;
        return 4;
    }

    void bubbleSortByStatus(Project** projectsArray, int n) { //Function for bubble sorting each data by Status
        for (int i = 0; i < n - 1; ++i) {
            for (int j = 0; j < n - i - 1; ++j) {
                if (getStatusOrder(projectsArray[j]->status) > getStatusOrder(projectsArray[j+1]->status)) {
                    Project* temp = projectsArray[j];
                    projectsArray[j] = projectsArray[j+1];
                    projectsArray[j+1] = temp;
                }
            }
        }
    }

    string convertDateToComparableFormat(const string& date) const { //Function to convert the string into compatible date format
        if (date.length() == 10 && date[2] == '/' && date[5] == '/') {
            return date.substr(6, 4) + date.substr(3, 2) + date.substr(0, 2); //Set this in YYYY/MM/DD
        }
        return date;
    }

    void bubbleSortByDate(Project** projectsArray, int n) { //Function for bubble sorting each data by date submitted
        for (int i = 0; i < n - 1; ++i) {
            for (int j = 0; j < n - i - 1; ++j) {
                if (convertDateToComparableFormat(projectsArray[j]->dateSubmitted) > convertDateToComparableFormat(projectsArray[j+1]->dateSubmitted)) {
                    Project* temp = projectsArray[j];
                    projectsArray[j] = projectsArray[j+1];
                    projectsArray[j+1] = temp;
                }
            }
        }
    }

public:
    LinkedList() : head(NULL) {} //Constructor to initialise LinkedList with head pointing to NULL

    ~LinkedList() { //Destructor for LinkedList
        Node* current = head; //Start from the head
        while (current != NULL) { //Remove nodes in the list while current is not pointing to NULL
            Node* nextNode = current->next;
            delete current;
            current = nextNode;
        }
        head = NULL; //Ensure that the head is pointing to NULL once all nodes have been removed
    }

    void addProjectNode(const Project& newProject){//This function serves its purpose to insert 5 hardcoded projects
        Node* newNode = new Node(newProject);
        if (head == NULL) {
            head = newNode;
        } else {
            Node* current = head;
            while (current->next != NULL) {
                current = current->next;
            }
            current->next = newNode;
        }
    }

    bool isProjectIDUnique(const string& projectID) const { //To detect if the ProjectID is unique
        Node* current = head;
        while (current != nullptr) {
            if (current->data.projectID == projectID) {
                return false;
            }
            current = current->next;
        }
        return true;
    }

    bool isDigitsOnly(const string& str) const { //To detect if the ProjectID is in integers only
        if (str.empty()) return false;
        for (char c : str) {
            if (!isdigit(c)) {
                return false;
            }
        }
        return true;
    }

    bool isValidDateFormat(const string& date) const { //To detect if the date format is valid or not
        if (date.length() != 10) {
            return false;
        }
        if (date[2] != '/' || date[5] != '/') {
            return false;
        }
        for (int i = 0; i < 10; ++i) {
            if (i == 2 || i == 5) continue;
            if (!isdigit(date[i])) {
                return false;
            }
        }

        string dayStr = date.substr(0, 2);
        string monthStr = date.substr(3, 2);
        string yearStr = date.substr(6, 4);

        int day = stoi(dayStr);
        int month = stoi(monthStr);
        int year = stoi(yearStr);

        if (day < 1 || day > 31 || month < 1 || month > 12) {
            return false;
        }
        
        if (year < 2000 || year > 2025) {
            return false;
        }

        return true;
    }

    void addProjectInteractive(Project newProject) { //Add new project details
        string id_input = newProject.projectID;
        string date_input = newProject.dateSubmitted;

        while (!isDigitsOnly(id_input) || !isProjectIDUnique(id_input)) {
            if (!isDigitsOnly(id_input)) {
                cout << "Error: Project ID must contain only digits (0-9)." << endl;
            } else {
                cout << "Error: Project with ID '" << id_input << "' already exists. Please enter a unique ID." << endl;
            }
            cout << "Re-enter Project ID: ";
            getline(cin, id_input);
        }
        newProject.projectID = id_input;

        do {
            cout << "Date Submitted (DD/MM/YYYY) (Year 2000-2025): ";
            getline(cin, date_input);
            if (!isValidDateFormat(date_input)) {
                cout << "Invalid date format or year out of range. Please use DD/MM/YYYY (e.g., 29/04/2025) with year between 2000 and 2025." << endl;
            }
        } while (!isValidDateFormat(date_input));
        newProject.dateSubmitted = date_input;

		//Using std::stack from the standard library
        std::stack<Milestone*> tempMilestonesStack; //Storing milestone in a temporary stack
        int choice;
        string milestoneDesc;

        cout << "\n--- Adding Milestones (Max 5) ---" << endl; //Max of 5 milestones only
        do {
            cout << "1. Add Milestone" << endl;
            cout << "2. Edit Last Milestone" << endl;
            cout << "3. Delete Last Milestone" << endl;
            cout << "4. View Current Milestones" << endl;
            cout << "5. Confirm Milestones" << endl;
            cout << "Enter your choice: ";
            while (!(cin >> choice)) {
                cout << "Invalid input. Please enter a number: "; //Ensures that the user input the correct answer
                cin.clear();
                clearInputBuffer();
            }
            clearInputBuffer();

            switch (choice) {
                case 1:
                    if (tempMilestonesStack.size() < 5) {
                        cout << "Enter milestone description: ";
                        getline(cin, milestoneDesc);
                        tempMilestonesStack.push(new Milestone(milestoneDesc));
                        cout << "Milestone added to temporary stack." << endl;
                    } else {
                        cout << "Maximum 5 milestones reached. Please confirm or edit existing." << endl;
                    }
                    break;
                case 2:
                    if (!tempMilestonesStack.empty()) { //To check if the stack is empty
                        cout << "Current last milestone: ";
                        tempMilestonesStack.top()->display(); //Retrieve the top element of the temporary stack
                        cout << endl;
                        cout << "Enter new description for last milestone: ";
                        getline(cin, milestoneDesc);
                        delete tempMilestonesStack.top(); // Delete the old Milestone object
                        tempMilestonesStack.pop(); // Remove the old element
                        tempMilestonesStack.push(new Milestone(milestoneDesc)); // Add updated milestone
                        cout << "Last milestone updated." << endl;
                    } else {
                        cout << "No milestones to edit." << endl;
                    }
                    break;
                case 3:
                    if (!tempMilestonesStack.empty()) { //To check if the stack is empty
                        cout << "Deleting last milestone: ";
                        tempMilestonesStack.top()->display(); //Retrieve the top element of the stack
                        cout << endl;
                        delete tempMilestonesStack.top(); // Delete the Milestone object
                        tempMilestonesStack.pop(); // Remove the element
                        cout << "Last milestone deleted." << endl;
                    } else {
                        cout << "No milestones to delete." << endl;
                    }
                    break;
                case 4:
                    if (tempMilestonesStack.empty()) { //To check if the stack is empty
                        cout << "No temporary milestones." << endl;
                    } else {
                        cout << "--- Current Temporary Milestones (Last added at top) ---" << endl;
                        std::stack<Milestone*> tempCopyStack = tempMilestonesStack; // Create a copy for display
                        Milestone* displayArr[5]; // Use a temp array to reverse for display
                        int displayCount = 0;
                        while (!tempCopyStack.empty()) {
                            displayArr[displayCount++] = tempCopyStack.top(); //each element in displayArr array is assigned to each top milestone in the copy stack
                            tempCopyStack.pop(); //Remove the top element from the copy stack
                        }
                        for (int i = displayCount -1; i >= 0; --i) { // Display in correct order (first added first)
                            cout << (displayCount - i) << ". "; // 1-indexed
                            displayArr[i]->display();
                            cout << endl;
                        }
                        cout << "------------------------------------" << endl;
                    }
                    break;
                case 5:
                    cout << "Confirming milestones..." << endl;
                    break;
                default:
                    cout << "Invalid choice. Please try again." << endl;
            }
        } while (choice != 5);

        // Transfer milestones from stack to project's permanent array
        Milestone* tempArr[5];
        int currentMilestoneCount = 0;
        while (!tempMilestonesStack.empty() && currentMilestoneCount < 5) {
            tempArr[currentMilestoneCount++] = tempMilestonesStack.top(); // Get element from the top element of the temporary stack
            tempMilestonesStack.pop(); // Then remove the top element from the stack
        }

        newProject.milestoneCount = 0; //Initially, the milestone count is zero
        for (int i = currentMilestoneCount - 1; i >= 0; --i) {
            newProject.milestones[newProject.milestoneCount++] = tempArr[i]; //Get element from the tempArr to the project's permanent array
        }
        
        addProjectNode(newProject);
        cout << "Project '" << newProject.projectID << "' added successfully to the main list." << endl;
    }

    void displayAllProjects() const { //Function to display all project details
        if (head == NULL) { //If project details is empty
            cout << "No project records to display." << endl;
            return;
        }
        Node* current = head; //Current starts at head
        cout << "\n--- All Project Records ---" << endl;
        while (current != NULL) { //Current transverse until it points at NULL
            current->data.displayProject(); //Project details will be displayed
            cout << "-------------------------" << endl;
            current = current->next; //Points to the next node
        }
    }
	//Setter and getter method for head since head is declared privately
    Node* getHead() const { return head; }
    void setHead(Node* newHead) { head = newHead; }

    void linearSearchByStudentName() { //Function to search using linear to find Student Name
        cout << "\n--- Searching by Student Name (Linear Search) ---" << endl;
        if (head == NULL) {
            cout << "No project records to search." << endl;
            return;
        }

        string searchPrefix;
        cout << "Enter Student Name (or first few letters) to search: ";
        getline(cin, searchPrefix);

        string lowerSearchPrefix = toLowerString(searchPrefix);

        Node* current = head;
        bool foundAny = false;
        cout << "\n--- Matching Projects ---" << endl;
        while (current != NULL) {
            string lowerStudentName = toLowerString(current->data.studentName);

            // Check if the student's name starts with the search prefix
            if (lowerStudentName.rfind(lowerSearchPrefix, 0) == 0) {
                current->data.displayProject();
                cout << "-------------------------" << endl;
                foundAny = true;
            }
            current = current->next;
        }

        if (!foundAny) { //If the student's name cannot be found
            cout << "No projects found with student names starting with '" << searchPrefix << "'." << endl;
        }
    }

    void binarySearchByProjectID() { //Function to search by binary to find ProjectID
        cout << "\n--- Searching by Project ID (Binary Search) ---" << endl;
        if (head == NULL) {
            cout << "No project records to search." << endl;
            return;
        }
        int count = 0;
        Node* current = head;
        while (current != NULL) {
            count++;
            current = current->next;
        }
        if (count == 0) { //If there is no project record
            cout << "No project records to search." << endl; 
            return;
        }
        Project** projectsArray = new Project*[count]; //Dynamically inititalise an array of Project pointers 
        current = head;
        int i = 0;
        while (current != NULL) {
            projectsArray[i++] = &(current->data);
            current = current->next;
        }
        
        bubbleSortByProjectID(projectsArray, count);
        cout << "List sorted by Project ID for Binary Search." << endl;
        string searchID;
        cout << "Enter Project ID to search: ";
        getline(cin, searchID);
        int low = 0;
        int high = count - 1;
        bool found = false;
        while (low <= high) {
            int mid = low + (high - low) / 2;
            if (projectsArray[mid]->projectID == searchID) {
                cout << "\nProject Found!" << endl;
                projectsArray[mid]->displayProject();
                found = true;
                break;
            } else if (projectsArray[mid]->projectID < searchID) {
                low = mid + 1;
            } else {
                high = mid - 1;
            }
        }
        if (!found) {
            cout << "Project with Project ID '" << searchID << "' not found." << endl;
        }
        delete[] projectsArray; //Deallocate the memory of projectsArray
    }

    void viewSubmissionSummary() { //Display unsorted submission summary
        cout << "\n--- Viewing Submission Summary ---" << endl;
        if (head == NULL) {
            cout << "No project records to display summary for." << endl;
            return;
        }
        int count = 0;
        Node* current = head;
        while (current != NULL) {
            count++;
            current = current->next;
        }
        if (count == 0) {
            cout << "No project records to display summary for." << endl;
            return;
        }
        Project** projectsArray = new Project*[count]; //Dynamically initialise the array of Project pointers
        current = head;
        int i = 0;
        while (current != NULL) {
            projectsArray[i++] = &(current->data);
            current = current->next;
        }
        int sortChoice; //Let the user to choose which sorting by categories
        cout << "\nSort Report By:" << endl;
        cout << "1. Project ID (Default)" << endl;
        cout << "2. Supervisor Name" << endl;
        cout << "3. Submission Status" << endl;
        cout << "4. Submission Date" << endl;
        cout << "Enter your choice: ";
        while (!(cin >> sortChoice)) {
            cout << "Invalid input. Please enter a number: "; //Ensures the user to enter the correct answer
            cin.clear();
            clearInputBuffer(); 
        }
        clearInputBuffer();
        switch (sortChoice) {
            case 1:
                bubbleSortByProjectID(projectsArray, count);
                cout << "\n--- Report Sorted by Project ID ---" << endl;
                break;
            case 2:
                bubbleSortBySupervisor(projectsArray, count);
                cout << "\n--- Report Sorted by Supervisor Name ---" << endl;
                break;
            case 3:
                bubbleSortByStatus(projectsArray, count);
                cout << "\n--- Report Sorted by Submission Status ---" << endl;
                break;
            case 4:
                bubbleSortByDate(projectsArray, count);
                cout << "\n--- Report Sorted by Submission Date ---" << endl;
                break;
            default:
                cout << "Invalid sort choice. Displaying unsorted report." << endl;
                break;
        }
        cout << "\nProject ID\tStudent Name\tTopic\t\tMilestones Completed\tStatus\t\tDate Submitted" << endl;
        cout << "------------------------------------------------------------------------------------------------------" << endl;
        for (int j = 0; j < count; ++j) {
            cout << projectsArray[j]->projectID << "\t\t";
            cout << projectsArray[j]->studentName << "\t\t";
            string topicDisplay = projectsArray[j]->topic;
            if (topicDisplay.length() > 15) {
                topicDisplay = topicDisplay.substr(0, 12) + "...";
            }
            cout << topicDisplay << "\t\t";
            cout << projectsArray[j]->milestoneCount << "/5\t\t\t";
            cout << projectsArray[j]->status << "\t\t";
            cout << projectsArray[j]->dateSubmitted << endl;
        }
        cout << "------------------------------------------------------------------------------------------------------" << endl;
        int completedCount = 0;
        int inProgressCount = 0;
        int overdueCount = 0;
        current = head;
        while (current != NULL) {
            if (current->data.status == "Completed") {
                completedCount++;
            } else if (current->data.status == "In Progress") {
                inProgressCount++;
            } else if (current->data.status == "Overdue") {
                overdueCount++;
            }
            current = current->next;
        }
        cout << "\n--- Submission Status Summary ---" << endl;
        cout << "Completed Projects: " << completedCount << endl;
        cout << "In Progress Projects: " << inProgressCount << endl;
        cout << "Overdue Projects: " << overdueCount << endl;
        cout << "Total Projects: " << count << endl;
        cout << "---------------------------------" << endl;
        delete[] projectsArray; //Deallocate the memory of projectsArray
    }
};

void displayMainMenu() { //Function to display main menu
    cout << "\n--- GradTrack - Final Year Project Submission Tracker ---" << endl;
    cout << "1. Add New Project Record" << endl;
    cout << "2. View Project Record (Search)" << endl;
    cout << "3. View Submission Summary (Sorting)" << endl;
    cout << "4. Display All Project Records" << endl;
    cout << "5. Exit" << endl;
    cout << "Enter your choice: ";
}

void clearInputBufferGlobal() { //A function to clear any leftover characters to prevent unintended behaviour
    cin.ignore(9999, '\n');
}

int main() {
    LinkedList projectList; //Create projectList as an object to LinkedList

    // Hardcoded initial data by using addProjectNode
    Project p1("009", "Ahmad Azmi", "Dr. Liew", "AI-Powered Chatbot System", "29/04/2025", "In Progress");
    p1.milestones[p1.milestoneCount++] = new Milestone("Proposal");
    p1.milestones[p1.milestoneCount++] = new Milestone("Prototype");
    p1.milestones[p1.milestoneCount++] = new Milestone("Report");
    projectList.addProjectNode(p1);

    Project p2("010", "Nur Izzah", "Prof. Tan", "IoT Smart Farming", "25/04/2025", "Completed");
    p2.milestones[p2.milestoneCount++] = new Milestone("Proposal");
    p2.milestones[p2.milestoneCount++] = new Milestone("Prototype");
    p2.milestones[p2.milestoneCount++] = new Milestone("Report Draft");
    p2.milestones[p2.milestoneCount++] = new Milestone("Demo");
    p2.milestones[p2.milestoneCount++] = new Milestone("Final Report");
    projectList.addProjectNode(p2);

    Project p3("011", "Chong Wei", "Dr. Ang", "AR-based Learning Platform", "20/04/2025", "Overdue");
    p3.milestones[p3.milestoneCount++] = new Milestone("Proposal");
    projectList.addProjectNode(p3);

    Project p4("004", "Diana Prince", "Dr. Liew", "Blockchain for Supply Chain", "20/05/2024", "In Progress");
    p4.milestones[p4.milestoneCount++] = new Milestone("Proposal");
    p4.milestones[p4.milestoneCount++] = new Milestone("Literature Review");
    projectList.addProjectNode(p4);

    Project p5("005", "Ethan Hunt", "Prof. Tan", "Cybersecurity Threat Detection", "28/05/2000", "In Progress");
    p5.milestones[p5.milestoneCount++] = new Milestone("Proposal");
    projectList.addProjectNode(p5);

    int mainChoice;
    do {
        displayMainMenu(); //Display main menu
        while (!(cin >> mainChoice)) {
            cout << "Invalid input. Please enter a number: "; //Ensure that the user inputs the right answer
            cin.clear();
            clearInputBufferGlobal(); //Remove whitespaces or any leftover character
        }
        clearInputBufferGlobal();
		system("cls"); //Reset the terminal console to increase readability
        switch (mainChoice) {
            case 1: { // Add New Project Record
                cout << "\n--- Enter New Project Details ---" << endl;
                string id, sName, sup, top, stat;

                do {
                    cout << "Project ID (digits only): ";
                    getline(cin, id);
                    if (!projectList.isDigitsOnly(id)) {
                        cout << "Error: Project ID must contain only digits (0-9)." << endl;
                    } else if (!projectList.isProjectIDUnique(id)) {
                        cout << "Error: Project with ID '" << id << "' already exists. Please enter a unique ID." << endl;
                    }
                } while (!projectList.isDigitsOnly(id) || !projectList.isProjectIDUnique(id));

                cout << "Student Name: ";
                getline(cin, sName);
                cout << "Supervisor: ";
                getline(cin, sup);
                cout << "Topic: ";
                getline(cin, top);
                cout << "Status (e.g., In Progress, Completed, Overdue): ";
                getline(cin, stat);

                Project newProj(id, sName, sup, top, "", stat);
                system("cls");
                projectList.addProjectInteractive(newProj);
                break;
            }
            case 2: { // View Project Record
                cout << "\n--- View Project Record ---" << endl;
                cout << "1. Search by Student Name" << endl;
                cout << "2. Search by Project ID" << endl;
                cout << "Enter your search choice: ";
                int searchChoice;
                while (!(cin >> searchChoice)) {
                    cout << "Invalid input. Please enter a number: ";
                    cin.clear();
                    clearInputBufferGlobal();
                }
                clearInputBufferGlobal();
                if (searchChoice == 1) {
                    projectList.linearSearchByStudentName();
                } else if (searchChoice == 2) {
                    projectList.binarySearchByProjectID();
                } else {
                    cout << "Invalid search choice." << endl;
                }
                break;
            }
            case 3: // View Submission Summary
                projectList.viewSubmissionSummary();
                break;
            case 4: // Display All Project Records
                projectList.displayAllProjects();
                break;
            case 5: // Exit
                cout << "Exiting GradTrack. Goodbye!" << endl;
                break;
            default:
                cout << "Invalid choice. Please enter a number between 1 and 5." << endl;
        }
    } while (mainChoice != 5);

    return 0;
}
