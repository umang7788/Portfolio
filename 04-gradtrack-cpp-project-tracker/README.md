# 04 — GradTrack: Academic Project Submission Tracker

**Role:** C++ Developer  
**Tech Stack:** C++ (STL `stack`, custom Singly Linked List, manual heap memory management, Binary Search)  

---

## Project Overview

**GradTrack** is a command-line academic project and milestone tracking application built in **C++** to help students and supervisors record final-year project submissions, track up to five sequential milestones per project, undo accidental milestone updates, and search records efficiently.

---

## Key Contributions & Data Structures

- **Custom Singly Linked List & Heap Management:**
  - Implemented dynamic project record nodes (`Project`) with explicit destructors (`~Project()`) and pointer deallocation to prevent memory leaks.
- **LIFO Stack Milestone Undo Buffer:**
  - Integrated `std::stack` to support undo/rollback operations on recently added project milestones.
- **Multi-Key Sorting & Binary Search:**
  - Implemented record sorting by Project ID, Student Name, and Submission Date paired with **Binary Search** for fast $O(\log n)$ record lookup and input validation.

---

## Folder Contents

- `src/` — C++ source files (`main.cpp` / `Project.cpp`)

---