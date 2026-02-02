#include <iostream>
#include <vector>
#include <iomanip>
#include <string>
#include <fstream>
#include <cctype>
using namespace std;

class Reading {
public:
    string stationName;
    char type; 
    double staffReading;
    double RL;

    Reading(string s, char t, double sr)
        : stationName(s), type(t), staffReading(sr), RL(0.0) {}
};

// ---------------------- Instrument Setup Class ----------------------
class InstrumentSetup {
private:
    double HOC;              // Height of Collimation

public:
    double startingRL;
    vector<Reading> readings;

    InstrumentSetup(double startRL)
        : startingRL(startRL), HOC(0.0) {}

    void addReading(const Reading& r) {
        readings.push_back(r);
    }

    void computeRLs() {
        double currentRL = startingRL;

        for (auto &r : readings) {
        if (r.type == 'B') {              // Back Sight
            HOC = currentRL + r.staffReading;
            r.RL = currentRL;
        }
        else if (r.type == 'I') {         // Intermediate Sight
            r.RL = HOC - r.staffReading;
        }
        else if (r.type == 'F') {         // Fore Sight
            r.RL = HOC - r.staffReading;
            currentRL = r.RL;             // move to new point
        }
        }
    }

    void printTable() const {
        cout << left << setw(12) << "Station"
            << setw(8)  << "Type"
            << setw(15) << "Staff"
            << setw(10) << "RL" << endl;

        cout << "---------------------------------------------\n";

        for (const auto &r : readings) {
            cout << left << setw(12) << r.stationName
                << setw(8)  << r.type
                << setw(15) << fixed << setprecision(3) << r.staffReading
                << setw(10) << fixed << setprecision(3) << r.RL << endl;
        }
    }

    void exportLevelingBook(int setupID) const {
        ofstream file("LevelingBook_Setup" + to_string(setupID) + ".txt");

        file << left << setw(12) << "Station"
            << setw(8)  << "Type"
            << setw(15) << "Staff"
            << setw(10) << "RL" << endl;

        file << "---------------------------------------------\n";

        for (const auto &r : readings) {
            file << left << setw(12) << r.stationName
                << setw(8)  << r.type
                << setw(15) << fixed << setprecision(3) << r.staffReading
                << setw(10) << fixed << setprecision(3) << r.RL << endl;
        }

        file.close();
    }
};

// ---------------------- Main Program ----------------------
int main() {
cout << "=== DIGITAL LEVELLING (HOC METHOD) ===\n";

        int numSetups;
        cout << "Enter number of instrument setups: ";
        cin >> numSetups;

        for (int s = 1; s <= numSetups; s++) {
        cout << "\n--- Instrument Setup " << s << " ---\n";

        double startRL;
        cout << "Enter starting RL (TBM): ";
        cin >> startRL;

        InstrumentSetup setup(startRL);

        int numReadings;
        cout << "Enter number of readings: ";
        cin >> numReadings;
        cin.ignore();

for (int i = 0; i < numReadings; ) {
        string station;
        char type;
        double staff;

        cout << "\nReading " << i + 1 << " Station Name: ";
        getline(cin, station);

        cout << "Reading Type (B = BS, I = IS, F = FS): ";
        cin >> type;
        type = toupper(type);

        if (type != 'B' && type != 'I' && type != 'F') {
            cout << "❌ Invalid type. Try again.\n";
            cin.ignore(1000, '\n');
            continue;
        }

    cout << "Staff Reading: ";
    cin >> staff;
    cin.ignore();

    setup.addReading(Reading(station, type, staff));
    i++;
}

setup.computeRLs();

cout << "\nLEVELLING BOOK\n";
setup.printTable();

setup.exportLevelingBook(s);
cout << "\n✔ Exported to LevelingBook_Setup" << s << ".txt\n";
}

cout << "\nAll levelling setups completed successfully.\n";
return 0;
}



