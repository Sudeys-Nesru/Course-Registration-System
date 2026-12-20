from operator import index
import customtkinter as ctk 
from tkinter import font, ttk
from tkinter import messagebox
from datetime import datetime
from database import create_connection

from student_function import validate_student

def create_app():
    #configure application appearance
    ctk.set_appearance_mode("light")
    ctk.set_default_color_theme("blue")

    #create the main window
    app = ctk.CTk()

    #connect to sqlite database
    connection = create_connection()

    if connection is None:
         messagebox.showerror(
              "Database Connection Error",
              "Cannot open the SQLlite database."
         )
         app.destroy()
         return
         
    

    #set window titel 
    app.title("Course Registration System")

    #set window size
    app.geometry("1100x700")

    #configure window resizing 
    app.resizable(True,True)

    #configure the main window layout
    app.grid_columnconfigure(0,weight=0)
    app.grid_columnconfigure(1,weight=1)
    app.grid_rowconfigure(1,weight=1)

    #dashboard header
    header = ctk.CTkFrame(app,height=75,corner_radius=0)
    header.grid(row=0,column=0,columnspan=2,sticky="ew")
    header.grid_columnconfigure(0,weight=1)

    heading = ctk.CTkLabel(header,text="COURSE REGISTRATION SYSTEM",font=("Arial",24,"bold"),text_color=("#173B70","#FFFFFF"))
    heading.grid(row=0,column=0,padx=25,pady=20,sticky="w")

    #function to switch between light and dark mode
    current_mode = "light"
    def toggle_appearance():
        nonlocal current_mode
        if current_mode == "light":
            current_mode = "dark"
            ctk.set_appearance_mode("dark")
            theme_button.configure(text="Light Mode")
        else:
             current_mode = "light"
             ctk.set_appearance_mode("light")
             theme_button.configure(text="Dark Mode")
        #update all table colors
        apply_table_style()
        #update alternating row colors
        colors = table_colors[current_mode]
        for table in (student_table,course_table,registration_table):
             table.tag_configure("oddrow",
                                 background=colors["background"],
                                 foreground=colors["foreground"]
                                  
                                 )
             table.tag_configure(
                  "evenrow",
                  background=colors["alternate"],
                  foreground=colors["foreground"]
             )
        
        
    #theme switching button
    theme_button = ctk.CTkButton(
         header,
         text="Dark Mode",
         command=toggle_appearance,
         width=120,
         height=35,
         corner_radius=8,
         font=("Arial",13,"bold"),
         fg_color="#315B91",
         hover_color="#426FA8"
    )
    theme_button.grid(row=0,column=1,padx=20,pady=20,)

         

    #sidebar
    sidebar = ctk.CTkFrame(app,width=210,corner_radius=0,fg_color="#173B70")
    sidebar.grid(row=1,column=0,sticky="nsew")
    sidebar_heading = ctk.CTkLabel(sidebar,text="MAIN MENU",font=("Arial",16,"bold"),text_color="white")
    sidebar_heading.pack(pady=(30,20))

    #main content area
    content_frame = ctk.CTkFrame(app,corner_radius=0)
    content_frame.grid(row=1,column=1,padx=15,pady=15,sticky="nsew")
    content_frame.grid_rowconfigure(0,weight=1)
    content_frame.grid_columnconfigure(0,weight=1)
    #create the four pages
    dashboard_tab = ctk.CTkFrame(content_frame)
    students_tab = ctk.CTkFrame(content_frame)
    courses_tab = ctk.CTkFrame(content_frame)
    registration_tab = ctk.CTkFrame(content_frame)

    for page in(dashboard_tab,students_tab,courses_tab,registration_tab):
         page.grid(row=0,column=0,sticky="nsew")

    #navigation fuction
    def show_page(page):
         page.tkraise()

    #dashboard page summary cards

    dashboard_tab.grid_columnconfigure(0,weight=1)
    dashboard_tab.grid_rowconfigure(1,weight=0)
    dashboard_tab.grid_rowconfigure(2,weight=1)
    dashboard_tab.grid_rowconfigure(3,weight=0)

    #dashboard heading
    dashboard_title = ctk.CTkLabel(
         dashboard_tab,
         text = "Dashboard Overview",
         font=("Arial",24,"bold"),
         text_color=("#173B70","#FFFFFF")
    )
    dashboard_title.grid(row=0,column=0,padx=25,pady=(15,5),sticky="w")
    #frame holding the three dashboard cards
    dashboard_cards_frame = ctk.CTkFrame(
         dashboard_tab,
         fg_color="transparent"

    )
    dashboard_cards_frame.grid(
         row=1,column=0,padx=20,pady=(5,0),sticky="new"
    )
    dashboard_cards_frame.grid_columnconfigure((0,1,2),weight=1,uniform="dashboard_cards")
    #total student cards
    student_card = ctk.CTkFrame(
         dashboard_cards_frame,
         corner_radius=15,
         fg_color=("#EAF1F9","#1F2A3C")
    )
    student_card.configure(height=110)
    student_card.pack_propagate(False)
    student_card.grid(row=0,column=0,padx=10,pady=10,sticky="ew")
    student_card_title = ctk.CTkLabel(
         student_card,
         text="Total Students",
         font=("Arial",14,"bold"),
         text_color=("#173B70","#FFFFFF")
    )
    student_card_title.pack(pady=(10,3))
    student_count_label = ctk.CTkLabel(
         student_card,
         text="0",
         font=("Arial",27,"bold"),
         text_color=("#1D65A6","#64A5E8")
    )
    student_count_label.pack(pady=3)

    student_card_caption = ctk.CTkLabel(
         student_card,
         text="Registered student records",
         font=("Arial",11),
         text_color=("#52647A","#B8C4D4")
    )
    student_card_caption.pack(pady=(3,10))

    #total courses card
    course_card = ctk.CTkFrame(
         dashboard_cards_frame,
         corner_radius=15,
         fg_color=("#EAF1F9","#1F2A3C")
    )
    course_card.configure(height=110)
    course_card.pack_propagate(False)
    course_card.grid(row=0,column=1,padx=10,pady=10,sticky="ew")

    course_card_title = ctk.CTkLabel(
         course_card,
         text="Total Courses",
         font=("Arial",14,"bold"),
         text_color=("#173B70","#FFFFFF")
    )
    course_card_title.pack(pady=(10,3))
    course_count_label = ctk.CTkLabel(
         course_card,
         text="0",
         font=("Arial",27,"bold"),
         text_color=("#239B75","#55C99D")
    )
    course_count_label.pack(pady=3)
    course_card_caption = ctk.CTkLabel(
         course_card,
         text="Availabel course records",
         font=("Arial",11),
         text_color=("#52647A","#B8C4D4")
    )
    course_card_caption.pack(pady=(3,10))

    #total registrations card
    registration_card = ctk.CTkFrame(
         dashboard_cards_frame,
         corner_radius=15,
         fg_color=("#EAF1F9","#1f2A3C")
    )
    registration_card.configure(height=110)
    registration_card.pack_propagate(False)
    registration_card.grid(row=0,column=2,padx=10,pady=10,sticky="ew")
    registration_card_title = ctk.CTkLabel(
         registration_card,
         text="Total Registrations",
         font=("Arial",14,"bold"),
         text_color=("#173B70","#FFFFFF")
    )
    registration_card_title.pack(pady=(10,3))
    registration_count_label = ctk.CTkLabel(
         registration_card,
         text="0",
         font=("Arial",27,"bold"),
         text_color=("#C17A25","#F0B45C")
    )
    registration_count_label.pack(pady=3)

    registration_card_caption = ctk.CTkLabel(
         registration_card,
         text="Total registration records",
         font=("Arial",11),
         text_color=("#52647A","#B8C4D4")
    )
    registration_card_caption.pack(pady=(3,10))

    #frame holding the lower dash board
    dashboard_lower_frame = ctk.CTkFrame(
         dashboard_tab,
         fg_color="transparent"
    )
    dashboard_lower_frame.grid(row=2,column=0,padx=20,pady=(0,5),sticky="nsew")
    dashboard_lower_frame.grid_columnconfigure(0,weight=1)
    dashboard_lower_frame.grid_columnconfigure(1,weight=1)
    dashboard_lower_frame.grid_rowconfigure(0,weight=1)

    #registration overview panel
    registration_overview_frame = ctk.CTkFrame(
         dashboard_lower_frame,
         corner_radius=12,
         fg_color=("white","#263449")
    )
    registration_overview_frame.grid(row=0,column=0,padx=(0,5),pady=10,sticky="nsew")
    #blue heading bar
    overview_heading_frame = ctk.CTkFrame(
         registration_overview_frame,
         corner_radius=8,
         fg_color=("#174A91","#174A91"),
         height=50
         )
    overview_heading_frame.pack(fill="x",padx=0,pady=0)
    overview_heading_frame.pack_propagate(False)

    overview_heading = ctk.CTkLabel(
         overview_heading_frame,
         text="Registration Overview",
         font=("Arial",19,"bold"),
         text_color="white"
    )
    overview_heading.pack(side="left",padx=18,pady=10)
    #frame holding the course regustration chart
    overview_chart_frame = ctk.CTkFrame(
         registration_overview_frame,
         fg_color="transparent"
    )
    overview_chart_frame.pack(
         fill="both",expand=True,padx=15,pady=15
    )

    #recent registration panel
    recent_registrations_frame = ctk.CTkFrame(
         dashboard_lower_frame,
         corner_radius=12,
         fg_color=("white","#263449")
    )
    recent_registrations_frame.grid(row=0,column=1,padx=(5,0),pady=10,sticky="nsew")

    #blue heading bar
    recent_heading_frame = ctk.CTkFrame(
         recent_registrations_frame,
         corner_radius=8,
         fg_color="#174A91",
         height=50
    )
    recent_heading_frame.pack(fill="x",padx=0,pady=0)
    recent_heading_frame.pack_propagate(False)
    recent_heading = ctk.CTkLabel(
         recent_heading_frame,
         text="Recent Registrations",
         font=("Arial",19,"bold"),
         text_color="white"
    )
    recent_heading.pack(side="left",padx=18,pady=10)
    #frame holding the recent registrations table
    recent_table_frame = ctk.CTkFrame(
         recent_registrations_frame,
         fg_color="transparent"
    )
    recent_table_frame.pack(fill="both",expand=True,padx=10,pady=10)
    #recent registrations table
    recent_registrations_table = ttk.Treeview(
         recent_table_frame,
         columns=("student","course","semester","year"),
         show="headings",
         height=5
    )
    #table heading
    recent_registrations_table.heading("student",text="Student ID")
    recent_registrations_table.heading("course",text="Course Code")
    recent_registrations_table.heading("semester",text="Semester")
    recent_registrations_table.heading("year",text="Academic Year")
    #column widths
    recent_registrations_table.column("student",width=85,anchor="center")
    recent_registrations_table.column("course",width=90,anchor="center")
    recent_registrations_table.column("semester",width=85,anchor="center")
    recent_registrations_table.column("year",width=100,anchor="center")
    recent_registrations_table.pack(fill="both",expand=True)

    #quick actions panel
    quick_actions_frame = ctk.CTkFrame(
         dashboard_tab,
         corner_radius=12,
         fg_color=("white","#263449")
    )
    quick_actions_frame.grid(row=3,column=0,padx=20,pady=10,sticky="ew")
    #quick actions heading
    quick_actions_title = ctk.CTkLabel(
         quick_actions_frame,
         text="Quick Actions",
         font=("Arial",18,"bold"),
         text_color=("#173B70","#FFFFFF")
    )
    quick_actions_title.pack(
         anchor="w",
         padx=18,
         pady=(12,8)
    )
    #frame holding quick action buttons
    quick_buttons_frame = ctk.CTkFrame(
         quick_actions_frame,
         fg_color="transparent"
    )
    quick_buttons_frame.pack(
         fill="x",
         padx=15,
         pady=(5,15)
    )
    quick_buttons_frame.grid_columnconfigure((0,1,2),weight=1)
    #manage students button
    manage_students_button = ctk.CTkButton(
         quick_buttons_frame,
         text="Manage Students",
         command=lambda:
         show_page(students_tab),
         height=40,
         corner_radius=8,
         fg_color="#1D65A6",
         hover_color="#174D80",
         font=("Arial",13,"bold")
    )
    manage_students_button.grid(row=0,column=0,padx=8,sticky="ew")

    #manage courses button
    manage_courses_button = ctk.CTkButton(
         quick_buttons_frame,
         text="Manage Courses",
         command=lambda:
         show_page(courses_tab),
         height=40,
         corner_radius=8,
         fg_color="#16856B",
         hover_color="#116B56",
         font=("Arial",13,"bold")
    )
    manage_courses_button.grid(row=0,column=1,padx=8,sticky="ew")

    #manage registration button
    manage_registrations_button = ctk.CTkButton(
         quick_buttons_frame,
         text="Manage Registrations",
         command=lambda:
         show_page(registration_tab),
         height=40,
         corner_radius=8,
         fg_color="#7651A6",
         hover_color="#5D3D88",
         font=("Arial",13,"bold")
    )
    manage_registrations_button.grid(row=0,column=2,padx=8,sticky="ew")

    #function to display course registration overview
    def refresh_registration_chart():
         #clear previous chart contents
         for widget in overview_chart_frame.winfo_children():
                widget.destroy()
         cursor = connection.cursor()
         try:
            cursor.execute("""
                                SELECT 
                                    c.course_code,
                                    c.course_name,
                                COUNT(r.registration_id)
                                FROM courses c
                                LEFT JOIN registrations r
                                    ON c.course_code = r.course_code
                                GROUP BY c.course_code,c.course_name
                                    ORDER BY
                                COUNT(r.registration_id) DESC

                                """)
            records = cursor.fetchall()
            if not records:
                no_data_label = ctk.CTkLabel(
                overview_chart_frame,
                text="NO courses available yet.",
                font=("Arial",14),
                text_color="gray"

                        )
                no_data_label.pack(pady=20)
                return
            maximum = max(record[2] for record in records)
            maximum = max(maximum,1)
            for course_code, course_name, total in records:
                course_frame = ctk.CTkFrame(
                overview_chart_frame,
                fg_color="transparent"
                        )
                course_frame.pack(fill="x",pady=3)
                course_info_frame = ctk.CTkFrame(
                     course_frame,
                     fg_color="transparent"
                )
                course_info_frame.pack(fill="x")
                course_label = ctk.CTkLabel(
                     course_info_frame,
                     text=f"{course_code} - {course_name}",
                     font=("Arial",12,"bold"),
                     anchor="w"
                )
                course_label.pack(side="left")
                count_label = ctk.CTkLabel(
                     course_info_frame,
                     text=str(total),
                     font=("Arial",11),
                     anchor="e"
                )
                count_label.pack(side="right")
                progress = ctk.CTkProgressBar(
                course_frame,
                height=12,
                progress_color="#2875D2"
                        )
                progress.pack(fill="x",pady=(0,0))
                progress.set(total / maximum)
         except Exception as e:
                     messagebox.showerror(
                          "Registration Chart Error",str(e)
                     )
         finally:
                cursor.close()         

    #function to load the five most recent registrations
    def refresh_recent_registrations():
         #clear old records from the table
         for item in recent_registrations_table.get_children():
              recent_registrations_table.delete(item)
         cursor = connection.cursor()
         try:
              cursor.execute(
                   """
                        SELECT 
                              student_id,
                              course_code,
                              semester,
                              academic_year
                        FROM registrations
                        ORDER BY registration_date DESC, registration_id DESC
                        LIMIT 5
                   """
              )
              records = cursor.fetchall()
              for record in records:
                   recent_registrations_table.insert(
                        "",
                        "end",
                        values=record
                   )
         except Exception as e:
            messagebox.showerror(
                 "Recent Registrations Error",str(e)
            )
         finally:
              cursor.close()

    #function to get dashboard numbers directly from sqlite
    def refresh_dashboard():
         cursor = connection.cursor()
         try:
              cursor.execute("SELECT COUNT(*) FROM students")
              total_students = cursor.fetchone()[0]
              cursor.execute("SELECT COUNT(*) FROM courses")
              total_courses = cursor.fetchone()[0]
              cursor.execute("SELECT COUNT(*) FROM registrations")
              total_registrations = cursor.fetchone()[0]

              student_count_label.configure(text=str(total_students))
              course_count_label.configure(text=str(total_courses))
              registration_count_label.configure(text=str(total_registrations))
         except Exception as e:
              messagebox.showerror("Dashboard Error",str(e))
         finally:
              cursor.close()
    #function to refresh dashboard when its opened
    def show_dashboard_page():
         refresh_dashboard()
         refresh_recent_registrations()
         refresh_registration_chart()
         show_page(dashboard_tab)







    #sidebar navigation buttons
    
    dashboard_nav = ctk.CTkButton(
         sidebar,
         text="Dashboard",
         command=show_dashboard_page,
         
         fg_color="#315B91",
         hover_color="#426FA8"
    )
    dashboard_nav.pack(fill="x",padx=15,pady=8)

    student_nav = ctk.CTkButton(sidebar,
                                text="Students",
                                command=lambda:
                                show_page(students_tab),
                                fg_color="#315B91",
                                hover_color="#426FA8"    
                                )
    student_nav.pack(fill="x",padx=15,pady=8)
    course_nav = ctk.CTkButton(
         sidebar,
         text="Courses",
         command=lambda:
         show_page(courses_tab),
         fg_color="#315B91",
         hover_color="#426FA8"
    )
    course_nav.pack(fill="x",padx=15,pady=8)
    registraion_nav = ctk.CTkButton(sidebar,
                                    text="Registration",
                                    command=lambda:
                                    show_page(registration_tab),
                                    fg_color="#315B91",
                                    hover_color="#426FA8"
                                    )
    registraion_nav.pack(fill="x",padx="15",pady=8)

    #show dashboard page first and load current numbers
    show_dashboard_page()

    #configure students page layout
    students_tab.grid_columnconfigure(0,weight=1)
    students_tab.grid_columnconfigure(1,weight=2)
    students_tab.grid_rowconfigure(0,weight=1)
        
    #==========================================
    #student tab - input form
    #==========================================

    #create student infromation card
    student_form = ctk.CTkFrame(students_tab,corner_radius=15,fg_color=("white","#263449"))
    student_form.grid(row=0,column=0,padx=15,pady=15,sticky="nsew")
    student_form.grid_columnconfigure(1,weight=1)

    #form heading
    student_heading = ctk.CTkLabel(student_form,text="Student Information",font=("Arial",20,"bold"),text_color=("#173B70","#FFFFFF"))   
    student_heading.grid(row=0,column=0,columnspan=2,padx=15,pady=(25,20))

    #student id
    student_id_label = ctk.CTkLabel(student_form,text="Student ID:",font=("Arial",14,"bold"))
    student_id_label.grid(row=1,column=0,padx=15,pady=12,sticky="w")

    student_id_entry = ctk.CTkEntry(student_form,placeholder_text="Enter Student ID",height=38,corner_radius=8,border_width=1)
    student_id_entry.grid(row=1,column=1,padx=15,pady=12,sticky="ew")

    #full name
    student_name_label = ctk.CTkLabel(student_form,text="Full Name:",font=("Arial",14,"bold"))
    student_name_label.grid(row=2,column=0,padx=15,pady=12,sticky="w")

    student_name_entry = ctk.CTkEntry(student_form,placeholder_text="Enter Full Name",height=38,corner_radius=8,border_width=1)
    student_name_entry.grid(row=2,column=1,padx=15,pady=12,sticky="ew")

    #department
    department_label = ctk.CTkLabel(student_form,text="Department:",font=("Arial",14,"bold"))
    department_label.grid(row=3,column=0,padx=15,pady=12,sticky="w")

    department_entry = ctk.CTkComboBox(student_form,
                                       values=[
                                            "Chemical Engineering",
                                            "Civil Engineering",
                                            "Computer Science",
                                            "Construction Technology and Management",
                                            "Electrical and Computer Engineering",
                                            "Fashion Design",
                                            "Food Process Engineering",
                                            "Garment Engineering",
                                            "Hydraulics and Water Resources Engineering",
                                            "Information System",
                                            "Information Technology",
                                            "Mechanical Engineering",
                                            "Software Engineering",
                                            "Textile Engineering"
                                       ],
                                       state="readonly",
                                       height=38,
                                       corner_radius=8,
                                       border_width=1
                                       )
    department_entry.set("Select Department")
    department_entry.grid(row=3,column=1,padx=15,pady=12,sticky="ew")

    #year of study
    year_label = ctk.CTkLabel(student_form,text="Year of Study:",font=("Arial",14,"bold"))
    year_label.grid(row=4,column=0,padx=15,pady=12,sticky="w")
    year_entry = ctk.CTkComboBox(student_form,
                              values=["1","2","3","4","5","6","7"],
                              state="readonly",
                              height=38,
                              corner_radius=8,
                              border_width=1)
    year_entry.set("Select Year")
    year_entry.grid(row=4,column=1,padx=15,pady=12,sticky="ew")


    def clear_fields():
        student_id_entry.delete(0,"end")
        student_name_entry.delete(0,"end")
        student_id_entry.configure(placeholder_text="Enter Student ID")
        student_name_entry.configure(placeholder_text="Enter Full Name")
        department_entry.set("Select Department")
        year_entry.set("Select Year")
    # add student  function
    def add_student():
        student_id = student_id_entry.get().strip()
        student_name = student_name_entry.get().strip()
        department = department_entry.get().strip()
        year = year_entry.get().strip()

        error_message = validate_student(student_id,student_name,department,year)

        if error_message is not None:
            messagebox.showwarning("Missing Information",error_message)
            return
        else:
            #check whether the student id already exists
            for item in student_table.get_children():
                existing_values = student_table.item(item,"values")
                if existing_values[0].lower() == student_id.lower():
                    messagebox.showwarning(
                        "Duplicate ID",
                        "This Student ID already exists."
                    )
                    return

                #add student information to the table
        
        #save students information to my sql
        cursor=None
        try:
            cursor = connection.cursor()
            query = """INSERT INTO students (student_id,full_name,department,year_of_study)VALUES(?,?,?,?)"""
            values = (student_id,student_name,department,year)
            cursor.execute(query,values)
            connection.commit()
           

            #refresh the student table from mysql
            load_students_from_database()
            load_students()

            messagebox.showinfo(
                "Success",
                "Student added successfully!"
            )
            clear_fields()
        except Exception as e:
            connection.rollback()
            messagebox.showerror("Database Error",str(e))
        finally:
            if cursor is not None:
                cursor.close()

    def select_student(event):
        selected_item = student_table.selection()
        if selected_item:
            student=student_table.item(selected_item[0],"values")

            #put selected student information  into the inout fields

            student_id_entry.delete(0,"end")
            student_id_entry.insert(0,student[0])
            student_name_entry.delete(0,"end")
            student_name_entry.insert(0,student[1])
            department_entry.delete(0,"end")
            department_entry.insert(0,student[2])
            year_entry.delete(0,"end")
            year_entry.insert(0,student[3])
    def update_student():
        student_id = student_id_entry.get().strip()
        student_name = student_name_entry.get().strip()
        department = department_entry.get().strip()
        year = year_entry.get().strip()

        error_message = validate_student(
            student_id,student_name,department,year
        )
        if error_message is not None:
            messagebox.showwarning("Missing Information",error_message)
            return
        selected_item = student_table.selection()
        if not selected_item:
            messagebox.showwarning("No Selection",
                                   "please select a student to update."
                                   )
            return

        #check whether the student id already exists
        for item in student_table.get_children():
            student = student_table.item(item,"values")
            if student[0].lower() == student_id.lower() and item != selected_item[0]:
                messagebox.showwarning(
                    "Duplicate Student ID",
                    "This Student ID already exists!"
                )
                return
            
        #get the original student id
        old_student = student_table.item(selected_item[0],"values")
        old_student_id = old_student[0]

        #prevent changing student id if registrations exists
        try:
            if student_id != old_student_id:
                cursor = connection.cursor()
                cursor.execute(
                    "SELECT registration_id FROM registrations WHERE student_id = ?",(old_student_id,)
                 )
                existing_registrations = cursor.fetchall()
                cursor.close()
                if existing_registrations:
                          messagebox.showwarning(
                           "Student ID cannot be changed",
                           "This student already has registrations."
                           "You can update the student's other information,"
                           "but cannot change the Student ID."
                    )
                          return
                        
        except Exception as e:
            messagebox.showerror("Database Error",str(e))
            return
            
        #update student information in mysql
        cursor=None
        try:
            cursor = connection.cursor()
            query = """
                UPDATE students
                SET student_id = ?,
                    full_name = ?,
                    department = ?,
                    year_of_study = ?
                where student_id = ?
            """
            values = (
                student_id,
                student_name,
                department,
                year,
                old_student_id
            )
            cursor.execute(query,values)
            connection.commit()
            
            load_students_from_database()
            load_students()

            messagebox.showinfo(
                "Success",
                "Student information updated successfully!"
            )
            clear_fields()
        except Exception as e:
            connection.rollback()
            messagebox.showerror(
                "Database Error",str(e)
            )
        finally:
                if cursor is not None:
                    cursor.close()


        
    #function to search for a student
    def search_student():
        search_value = search_entry.get().strip().lower() 
        if search_value == "":
            messagebox.showwarning(
                "Empty Search",
                "Please enter a student ID or Full Name."
            )
            return

        found = False
        for item in student_table.get_children():
            student = student_table.item(item,"values")
            student_id = student[0].lower()
            student_name = student[1].lower()
            if search_value in student_id or search_value in student_name:
                student_table.selection_set(item)
                student_table.focus(item)
                student_table.see(item)
                found = True
                break
        if not found:
            messagebox.showinfo(
                "Not found",
                "No matching student was found."
            )   

    def delete_student():
        #check whether a student is selected
        selected_item=student_table.selection()
        if not selected_item:
            messagebox.showwarning(
                "No Selection",
                "Please select a student to delete"
            )    
            return
        # ask for confirmation
        confirm = messagebox.askyesno(
            "Confirm Deletion.",
            "Are you sure you want to delete this student?"
        )
        if confirm:
            student = student_table.item(selected_item[0],"values")
            student_id = student[0]
            cursor=None
            try:
                cursor = connection.cursor()
                #delete the student's registration first
                cursor .execute("Delete FROM registrations WHERE student_id = ?",(student_id,))
                #delte the student 
                cursor.execute("DELETE FROM students WHERE student_id = ?",(student_id,))
                connection.commit()
                

                #refresh the student table
                load_students_from_database()
                load_students()
                #refresh the registration table
                load_registration_from_database()

                #clear the input fields
                clear_fields()

                messagebox.showinfo(
                    "Success",
                    "Student deleted successfully!"
                )
            except Exception as e:
                connection.rollback()
                messagebox.showerror("Database Error",str(e))
            finally:
                    if cursor is not None:
                        cursor.close()

            
    #student action buttons
    add_button = ctk.CTkButton(student_form,
                               text="Add Student",
                               command=add_student,
                               height=40,
                               corner_radius=8,
                               fg_color="#1D65A6",
                               hover_color="#174D80",
                               font=("Arial",13,"bold")                              
                               )
    add_button.grid(row=5,column=0,padx=10,pady=12,sticky="ew")

    update_button = ctk.CTkButton(
         student_form,
         text="Update Student",
         command=update_student,
         height=40,
         corner_radius=8,
         fg_color="#287A68",
         hover_color="#1D5E50",
         font=("Arial",13,"bold")
    )
    update_button.grid(row=5,column=1,padx=10,pady=12,sticky="ew")

    delete_button = ctk.CTkButton(
         student_form,
         text="Delete Student",
         command=delete_student,
         height=40,
         corner_radius=8,
         fg_color="#C74747",
         hover_color="#9F3333",
         font=("Arial",13,"bold")
    )
    delete_button.grid(row=6,column=0,padx=10,pady=12,sticky="ew")

    clear_button = ctk.CTkButton(
         student_form,
         text="Clear Fields",
         command=clear_fields,
         height=40,
         corner_radius=8,
         fg_color="#64748B",
         hover_color="#475569",
         font=("Arial",13,"bold")
    )
    clear_button.grid(row=6,column=1,padx=10,pady=12,sticky="ew")

    #table colrs for light and dark modes
    table_colors = {
         "light":{
              "header":"#173B70",
              "background":"#EAF1F9",
              "alternate":"#DCE8F5",
              "foreground":"#263449",
              "selected":"#1D65A6",
              "selected_text":"white"
         },
         "dark":{
              "header":"#0F2A52",
              "background":"#1F2A3C",
              "alternate":"#263449",
              "foreground":"#FFFFFF",
              "selected":"#2F6DB5",
              "selected_text":"white"
         }
    }
    # function to style all data tables
    def apply_table_style():
         table_style = ttk.Style()
         table_style.theme_use("clam")
         mode = ctk.get_appearance_mode().lower()
         colors = table_colors[mode]
         table_style.configure("Treeview",
                               background=colors["background"],
                               foreground=colors["foreground"],
                               fieldbackground=colors["background"],
                               rowheight=35,
                               font=("Arial",11),
                               borderwidth=0          
                               )
         table_style.configure("Treeview.Heading",
                               background=colors["header"],
                               foreground="white",
                               font=("Arial",11,"bold"),
                               padding=10,
                               borderwidth=0
                               
                               )
         table_style.map(
              "Treeview",
              background=[("selected",colors["selected"])],
              foreground=[("selected",colors["selected_text"])]
         )
         #altering row columns
         table_style.configure(
              "Treeview",
              rowheight=35
         )
         table_style.configure(
              "Vertical.TScrollbar",
              background=colors["header"],
              troughcolor=colors["background"],
              bordercolor=colors["background"],
              arrowcolor="white"
         )
         table_style.configure(
              "Horizontal.TScrollbar",
              background=colors["header"],
              troughcolor=colors["background"],
              bordercolor=colors["background"],
              arrowcolor="white"
         )
    apply_table_style()
         
    #==================================
    #student record table
    #=================================

    #create a frame for the table 
    table_frame = ctk.CTkFrame(students_tab)
    table_frame.grid(row=0,column=1,padx=10,pady=15,sticky="nsew")
    table_frame.grid_columnconfigure(0,weight=1)
    table_frame.grid_rowconfigure(2,weight=1)

    #table heading
    table_heading = ctk.CTkLabel(
        table_frame,
        text="Student Records",
        font=("Arial",18,"bold"),
        text_color=("#173B70","#FFFFFF")
    )
    table_heading.grid(row=0,column=0,padx=10,pady=10)

    # search student input
    search_entry = ctk.CTkEntry(
        table_frame,
        placeholder_text="Search by Student ID or Full Name",
        width=250,
        height=35,
        corner_radius=8,
        border_width=1,
        font=("Arial",13)
    )
    search_entry.grid(row=1,column=0,padx=10,pady=10,sticky="w")

    #search button
    search_button = ctk.CTkButton(
        table_frame,
        text="Search",
        command=search_student,
        width=100,
        height=35,
            corner_radius=8,
            fg_color="#1D65A6",
            hover_color="#174D80",
            font=("Arial",13,"bold")
    )
    search_button.grid(row=1,column=1,padx=10,pady=10)

    #define table columns
    columns = ("student_id","full_name","department","year")
    
    #create the table 
    student_table = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings",
        height=8,
        takefocus=False
    )
    student_table.tag_configure(
         "oddrow",
         background=table_colors["light"]["background"],
         foreground=table_colors["light"]["foreground"]
    )
    student_table.tag_configure(
         "evenrow",
         background=table_colors["light"]["alternate"],
         foreground=table_colors["light"]["foreground"]

    )
    #create vertical scroll bar 
    student_scrollbar = ttk.Scrollbar(
        table_frame,
        orient="vertical",
        command=student_table.yview,
        style="Vertical.TScrollbar"
    )
    #connect scroll bar to the table 
    student_table.configure(
        yscrollcommand=student_scrollbar.set
    )

    #set column heading
    student_table.heading("student_id",text="Student Id ")
    student_table.heading("full_name",text="Full Name")
    student_table.heading("department",text="Department")
    student_table.heading("year",text="Year of Study")

    #set column width
    student_table.column("student_id",width=120)
    student_table.column("full_name",width=180)
    student_table.column("department",width=180)
    student_table.column("year",width=120)


    #display the table
    student_table.grid(row=2,column=0,padx=10,pady=10,sticky="nsew")

    student_table.bind("<<TreeviewSelect>>",select_student)

    student_scrollbar.grid(row=2,column=1,sticky="ns",pady=10)

    #load students from mysq database
    def load_students_from_database():
        cursor=None
        try:
            cursor = connection.cursor()
            cursor.execute("Select * FROM students")
            records = cursor.fetchall()
            for student in student_table.get_children():
                student_table.delete(student)
            for index, student in enumerate(records):
                tag = "oddrow" if index % 2 == 0 else "evenrow"
                student_table.insert("","end",values=student,tags=(tag,))
            
        except Exception as e:
            messagebox.showerror("Database Error",str(e))
        finally:
                if cursor is not None:
                    cursor.close()

    load_students_from_database()


    #============================================================
    # course management
    #============================================================

    # configur the course tab
    courses_tab.grid_columnconfigure(0,weight=1)
    courses_tab.grid_columnconfigure(1,weight=2)
    courses_tab.grid_rowconfigure(0,weight=1)

    #create course information form
    course_form = ctk.CTkFrame(courses_tab,corner_radius=15,fg_color=("#ffffff","#263449"))
    course_form.grid(row=0,column=0,padx=15,pady=15,sticky="nsew")
    

    #configure form  columns
    course_form.grid_columnconfigure(1,weight=1)

    #form heading
    course_heading = ctk.CTkLabel(
        course_form,
        text="Course Information",
        font=("Arial",20,"bold"),
        text_color=("#173B70","#FFFFFF")
    )
    course_heading.grid(row=0,column=0,columnspan=2,padx=15,pady=15)
    #course code 
    course_code_label = ctk.CTkLabel(course_form,text="Course Code:",font=("Arial",14,"bold"))
    course_code_label.grid(row=1,column=0,padx=15,pady=12,sticky="w")

    course_code_entry = ctk.CTkEntry(course_form,placeholder_text="Enter Course Code ",height=35,corner_radius=8,border_width=1)
    course_code_entry.grid(row=1,column=1,padx=15,pady=10)

    #course name
    course_name_label = ctk.CTkLabel(course_form,text="Course Name:",font=("Arial",14,"bold"))
    course_name_label.grid(row=2,column=0,padx=15,pady=12,sticky="w")

    course_name_entry = ctk.CTkEntry(course_form,placeholder_text="Enter Course Name",height=35,corner_radius=8,border_width=1)
    course_name_entry.grid(row=2,column=1,padx=15,pady=10)

    #department

    course_department_label = ctk.CTkLabel(course_form,text="Department:",font=("Arial",14,"bold"))
    course_department_label.grid(row=3,column=0,padx=15,pady=12,sticky="w")

    course_department_entry = ctk.CTkComboBox(course_form,
                                           values=[
                                                    "Chemical Engineering",
                                                    "Civil Engineering",
                                                    "Computer Science",
                                                    "Construction Technology and Management",
                                                    "Electrical and Computer Engineering",
                                                    "Fashion Design",
                                                    "Food Process Engineering",
                                                    "Garment Engineering",
                                                    "Hydraulics and Water Resources Engineering",
                                                    "Information System",
                                                    "Information Technology",
                                                    "Mechanical Engineering",
                                                    "Software Engineering",
                                                    "Textile Engineering"
                                                    ],
                                           state="readonly",
                                           height=35,
                                           corner_radius=8,
                                           border_width=1
                                           )
    course_department_entry.set("Select Department")
    course_department_entry.grid(row=3,column=1,padx=15,pady=10)

    #credit hours
    credit_hours_label = ctk.CTkLabel(course_form,text="Credit Hours:",font=("Arial",14,"bold"))
    credit_hours_label.grid(row=4,column=0,padx=15,pady=12,sticky="w")

    credit_hours_entry = ctk.CTkComboBox(course_form,
                                      values=["1","2","3","4","5","6","7"],
                                      state="readonly",
                                      height=35,
                                      corner_radius=8,
                                      border_width=1)
    credit_hours_entry.set("Select Credit Hours")
    credit_hours_entry.grid(row=4,column=1,padx=15,pady=10)

    #funstion to clear course input fields
    def clear_course_fields():
        course_code_entry.delete(0,"end")
        course_name_entry.delete(0,"end")
        course_code_entry.configure(placeholder_text="Enter Course Code")
        course_name_entry.configure(placeholder_text=("Enter course Name"))
        course_department_entry.set("Select Department")
        credit_hours_entry.set("Select Credit hour")

    #function to add a course
    def add_course():
        course_code = course_code_entry.get().strip()
        course_name = course_name_entry.get().strip()
        department = course_department_entry.get().strip()
        credit_hours = credit_hours_entry.get().strip()

        #check for empty fields
        if (course_code == "" or course_name == "" or department == "" or department == "Select Department" or credit_hours == "" or credit_hours == "Select Credit Hours" ):
            messagebox.showwarning(
                "Missing Informtion",
                "Please fill in all course information and select a department and credit hours."
            )
            return

        #check for duplicate course code
        for item in course_table.get_children():
            existing_values = course_table.item(item,"values")
            if existing_values[0].lower()== course_code.lower():
                messagebox.showwarning(
                    "Duplicate Course Code",
                    "This Course Code already exists."
                )
                return
            
        # save course information to mysql
        cursor=None
        try:
            cursor = connection.cursor()
            query = """
                INSERT INTO courses(course_code,course_name,department,credit_hours)
                VALUES (?,?,?,?)
                """
            values = (course_code,course_name,department,credit_hours)
            cursor.execute(query,values)
            connection.commit()
            

            #refresh course table from mysql
            load_courses_from_database()
            load_courses()

            messagebox.showinfo(
                "Success",
                "Course added successfully!"
            )
            clear_course_fields()
        except Exception as e:
            connection.rollback()
            messagebox.showerror("Database Error",str(e))
        finally:
            if cursor is not None:
                cursor.close()
                    
    #add course button
    add_course_button = ctk.CTkButton(
         course_form,
         text="Add Course",
         command=add_course,
         height=40,
         corner_radius=8,
         fg_color="#1D65A6",
         hover_color="#174D80",
         font=("Arial",13,"bold")
    )
    add_course_button.grid(row=5,column=0,padx=10,pady=12,sticky="ew")

    #clear fiels button
    clear_course_button = ctk.CTkButton(course_form,
                                        text="Clear Fields",
                                        command=clear_course_fields,
                                        height=40,
                                        corner_radius=8,
                                        fg_color="#64748B",
                                        hover_color="#475569",
                                        font=("Arial",13,"bold")
                                        
                                        )
    clear_course_button.grid(row=6,column=1,padx=10,pady=12,sticky="ew")

    #====================================
    #course  record table
    #====================================

    #create a frame for the course table
    course_table_frame = ctk.CTkFrame(courses_tab)
    course_table_frame.grid(row=0,column=1,padx=10,pady=15,sticky="nsew")

    #configure table frame
    course_table_frame.grid_columnconfigure(0,weight=1)

    #table heading
    course_table_heading = ctk.CTkLabel(course_table_frame,text="Course Records",font=("Arial",18,"bold"),text_color=("#173B70","#FFFFFF"))
    course_table_heading.grid(row=0,column=0,padx=10,pady=10)

    #search course input
    course_search_entry = ctk.CTkEntry(course_table_frame,
                                       placeholder_text="Search by Course Code or Name",
                                       width=250,
                                       height=35,
                                       corner_radius=8,
                                       border_width=1,
                                       font=("Arial",13))
    course_search_entry.grid(row=1,column=0,padx=10,pady=10,sticky="w")

    #define table columns
    course_columns = ("course_code",
                      "course_name",
                      "department",
                      "credit_hours"
                      
                      )
    #create the table
    course_table = ttk.Treeview(
        course_table_frame,
        columns=course_columns,
        show="headings",
        height=10,
        takefocus=False
    )
    course_table.tag_configure(
        "oddrow",
        background=table_colors["light"]["background"],
        foreground=table_colors["light"]["foreground"]
    )
    course_table.tag_configure(
         "evenrow",
         background=table_colors["light"]["alternate"],
         foreground=table_colors["light"]["foreground"]

    )
    
    #create vertical scroll bar
    course_scrollbar = ttk.Scrollbar(course_table_frame,
                                     orient="vertical",
                                     command=course_table.yview,
                                     style="Vertical.TScrollbar"
                                     )
    #connect scroll bar to table
    course_table.configure(yscrollcommand=course_scrollbar.set
                           )

    #set column heading
    course_table.heading("course_code",text="Course Code")
    course_table.heading("course_name",text="Course Name")
    course_table.heading("department",text="Department")
    course_table.heading("credit_hours",text="Credit Hours")

    #set column width
    course_table.column("course_code",width=120)
    course_table.column("course_name",width=180)
    course_table.column("department",width=180)
    course_table.column("credit_hours",width=120)

    #display the table
    course_table.grid(row=2,column=0,padx=10,pady=10,sticky="nsew")
    course_scrollbar.grid(row=2,column=1,sticky="ns",pady=10)

    #load courses from mysql
    def load_courses_from_database():
        cursor=None
        try:
            cursor = connection.cursor()
            cursor.execute("SELECT * FROM courses")
            records = cursor.fetchall()
            for course in course_table.get_children():
                course_table.delete(course)
            for index, course in enumerate(records):
                    tag = "oddrow" if index % 2 == 0 else "evenrow"
                    course_table.insert(
                    "",
                    "end",
                    values=course,
                    tags=(tag,)
                )
            
        except Exception as e:
            messagebox.showerror(
                "Database Error",
                str(e)
            )
        finally:
                if cursor is not None:
                    cursor.close()
    load_courses_from_database()

    #function to select a course
    def select_course(event):
        selected_item = course_table.selection()
        if selected_item:
            course = course_table.item(selected_item[0],"values")

            course_code_entry.delete(0,"end")
            course_code_entry.insert(0,course[0])
            course_name_entry.delete(0,"end")
            course_name_entry.insert(0,course[1])
            course_department_entry.delete(0,"end")
            course_department_entry.insert(0,course[2])
            credit_hours_entry.delete(0,"end")
            credit_hours_entry.insert(0,course[3])
    course_table.bind("<<TreeviewSelect>>",select_course)

    #function to upadte a course 
    def update_course():
        course_code  = course_code_entry.get().strip()
        course_name = course_name_entry.get().strip()
        department = course_department_entry.get().strip()
        credit_hours = credit_hours_entry.get().strip()

        #check for empty fields
        if (course_code == "" or course_name == "" or department == "" or department == "Select Department" or credit_hours == "" or credit_hours == "Select Credit Hours" ):
            messagebox.showwarning("Missing Information",
                                   "Please fill in all course information and select a department and credit hours.")
            return



        #check whether a course is selected 
        selected_item = course_table.selection()
        if not selected_item:
            messagebox.showwarning(
                "No Selection",
                "Please select a course to update."
            )
            return

        #check whether the course code already exists 
        for item in course_table.get_children():
            course = course_table.item(item,"values")
            if course[0].lower() == course_code.lower() and item != selected_item[0]:
                messagebox.showwarning(
                    "Duplicate Course Code",
                    "This Course Code already exists!"
                )
                return
            
        #get the original course code
        old_course = course_table.item(selected_item[0],"values")
        old_course_code = old_course[0]

        #prevent changing course code if registrations exists
        cursor=None
        try:
            if course_code != old_course_code:
                cursor = connection.cursor()
                cursor.execute(
                    "SELECT registration_id FROM registrations WHERE course_code = ?",(old_course_code,)
                )
                existing_registration = cursor.fetchall()
                
                if existing_registration:
                    messagebox.showwarning(
                        "Course Code Cannot Be Changed",
                        "This course already has registrations."
                        "You can update the other course information,"
                        "but cannot change the Course Code."
                    )
                    return
        except Exception as e:
            messagebox.showerror("Database Error",str(e))
            return
        finally:
                if cursor is not None:
                    cursor.close()
        
            
        cursor=None
        try:
            cursor = connection.cursor()

            query = """
                    UPDATE courses
                    SET course_code = ?,
                        course_name = ?,
                        department = ?,
                        credit_hours = ?
                    WHERE course_code = ?
                    """
            values = (
                course_code,
                course_name,
                department,
                credit_hours,
                old_course_code
            )

            cursor.execute(query,values)
            connection.commit()
            
            load_courses_from_database()
            load_courses()

            messagebox.showinfo(
                "Success",
                "Course updated successfully!"
            )

            clear_course_fields()
        except Exception as e:
            connection.rollback()
            messagebox.showerror("Database Error",str(e))
        finally:
                if cursor is not None:
                    cursor.close()

    #function to delete a course
    def delete_course():

        #check whether a course is selected
        selected_item = course_table.selection()
        if not selected_item:
            messagebox.showwarning(
                "No Selection",
                "Please select a course to delete."
            )
            return
        #ask for confimation
        confirm = messagebox.askyesno(
            "Confirm Deletion",
            "Are you sure you want to delete this course?\n"
            "All student registrations for this course will also be deleted"
        )
        if confirm:
            course = course_table.item(selected_item[0],"values")
            course_code = course[0]

            cursor=None
            try:
                cursor = connection.cursor()
                cursor.execute(
                    "DELETE FROM registrations WHERE course_code = ?",
                    (course_code,)
                )
                cursor.execute(
                    "DELETE FROM courses WHERE course_code = ?",
                    (course_code,)
                )
                connection.commit()
                cursor.close()

                load_courses_from_database()
                load_courses()
                load_registration_from_database()
                clear_course_fields()

                messagebox.showinfo(
                    "Success",
                    "Course deleted successfully!"
                )
            except Exception as e:
                connection.rollback()
                messagebox.showerror("Database Error",str(e))
            finally:
                    if cursor is not None:
                        cursor.close()

    # function to search for a course
    def search_course():
        search_value = course_search_entry.get().strip().lower()
        if search_value == "":
            messagebox.showwarning(
                "Empty Search",
                "Please enter a Course Code or Course Name."
            )
            return
        found = False

        for item in course_table.get_children():
            course = course_table.item(item,"values")
            course_code = course[0].lower()
            course_name = course[1].lower()

            if search_value in course_code or search_value in course_name:
                course_table.selection_set(item)
                course_table.focus(item)
                course_table.see(item)
                found = True
                break
        if not found:
            messagebox.showinfo(
                "Not Found",
                "No matching course was found."
            )
    #search course button
    search_course_button = ctk.CTkButton(
        course_table_frame,
        text="Search",
        command=search_course,
        width=100,
        height=35,
        corner_radius=8,
        fg_color="#1D65A6",
        hover_color="#174D80",
        font=("Arial",13,"bold")
    )
    search_course_button.grid(row=1,column=1,padx=10,pady=10)


    
    #delete course button
    delete_course_button = ctk.CTkButton(course_form,
                                         text="Delete Course",
                                         command=delete_course,
                                         height=40,
                                         corner_radius=8,
                                         fg_color="#C74747",
                                         hover_color="#9F3333")
    delete_course_button.grid(row=6,column=0,padx=10,pady=12,sticky="ew")

    #update course button
    update_course_button = ctk.CTkButton(course_form,
                                         text="Update Course",
                                         command=update_course,
                                         height=40,
                                         corner_radius=8,
                                         fg_color="#287A68",
                                         hover_color="#1D5E50",
                                         font=("Arial",13,"bold"))
    update_course_button.grid(row=5,column=1,padx=10,pady=12,sticky="ew")

    #==================================================
    # registration mangement
    #==================================================

    #configure registration tab
    registration_tab.grid_columnconfigure(0,weight=2)
    registration_tab.grid_columnconfigure(1,weight=3)
    registration_tab.grid_rowconfigure(0,weight=1)

    #create registration form
    registration_form = ctk.CTkFrame(registration_tab,corner_radius=15,fg_color=("#ffffff","#263449"))
    registration_form.grid(row=0,column=0,padx=10,pady=15,sticky="nsew")
    registration_form.grid_columnconfigure(1,weight=1)

    #form heading
    registration_heading = ctk.CTkLabel(registration_form,
                                        text="Student Course Registration",
                                        font=("Arial",20,"bold"),
                                        text_color=("#173B70","#FFFFFF")
                                        )
    registration_heading.grid(row=0,column=0,columnspan=2,padx=15,pady=15)

    #student selection
    student_label = ctk.CTkLabel(registration_form,text="Select Student:",font=("Arial",14,"bold"))
    student_label.grid(row=1,column=0,padx=15,pady=10)

    student_combo = ctk.CTkComboBox(registration_form,values=["Select Student"],height=38,corner_radius=8,font=("Arial",13),border_width=1)
    student_combo.grid(row=1,column=1,padx=15,pady=10)

    #course selection
    course_label = ctk.CTkLabel(registration_form,text="Select Course:",font=("Arial",14,"bold"))
    course_label.grid(row=2,column=0,padx=15,pady=10)

    course_combo = ctk.CTkComboBox(registration_form,values=["Select Course"],height=38,corner_radius=8,font=("Arial",13),border_width=1,)
    course_combo.grid(row=2,column=1,padx=15,pady=10)

    #semester
    semester_label = ctk.CTkLabel(registration_form,text="Semester:",font=("Arial",14,"bold"))
    semester_label.grid(row=3,column=0,padx=15,pady=10)

    semester_combo = ctk.CTkComboBox(registration_form,values=["Semester 1","Semester 2"],state="readonly",height=38,corner_radius=8,font=("Arial",13),border_width=1,)
    semester_combo.set("Semester 1")
    semester_combo.grid(row=3,column=1,padx=15,pady=10)

    #function to load students into drop down
    def load_students():
        student_list = []
        for item in student_table.get_children():
            student = student_table.item(item,"values")
            student_info = student[0] + "-" + student[1]
            student_list.append(student_info)
        student_combo.configure(values=student_list)
        if student_list:
                student_combo.set("Select Student")
        else:
                student_combo.set("No students available")
    
    #function to load courses into dropdown
    def load_courses():
        course_list = []
        for item in course_table.get_children():
            course = course_table.item(item,"values")
            course_info = course[0] + "-" + course[1]
            course_list.append(course_info)
        course_combo.configure(values=course_list)
        if course_list:
                course_combo.set("Select Course")
        else:
                course_combo.set("No courses available")
    load_students()
    load_courses()
    
    #academic year
    academic_year_label = ctk.CTkLabel(registration_form,text="Academic Year:",font=("Arial",14,"bold"))
    academic_year_label.grid(row=4,column=0,padx=15,pady=10)

    #generate academic year option
    current_date = datetime.now()
    if current_date.month >=8:
         current_academic_year = current_date.year
    else:
         current_academic_year = current_date.year - 1
    academic_year_options = [
         f"{year}/{year+1}"
         for year in range(
              current_academic_year - 3,
              current_academic_year + 3
         )
    ]
    #academic year dropdown
    academic_year_entry = ctk.CTkComboBox(registration_form,values=academic_year_options,state="readonly",border_width=1)
    academic_year_entry.set(
         f"{current_academic_year}/{current_academic_year + 1}"
    )
    academic_year_entry.grid(row=4,column=1,padx=15,pady=10)

    #===================================================
    #registration record table
    #===================================================

    registration_table_frame = ctk.CTkFrame(registration_tab)
    registration_table_frame.grid(row=0,column=1,padx=10,pady=15,sticky="nsew")
    registration_table_frame.grid_columnconfigure(0,weight=1)
    registration_table_frame.grid_rowconfigure(2,weight=1)

    registration_table_heading = ctk.CTkLabel(registration_table_frame,
                                              text="Registration Records",
                                              font=("Arial",20,"bold"),
                                              text_color=("#173B70","#FFFFFF")
                                              )
    registration_table_heading.grid(row=0,column=0,padx=10,pady=10)

    #search registration input
    registration_search_frame = ctk.CTkFrame(
         registration_table_frame,
         fg_color="transparent"
    )
    registration_search_frame.grid(row=1,column=0,columnspan=3,padx=5,pady=10,sticky="w")
    registration_search_entry = ctk.CTkEntry(
         registration_search_frame,
         placeholder_text="Search by Student ID or Course Code",
         width=260,
         height=35,
         corner_radius=8,
         border_width=1,
         font=("Arial",13)
    )
    registration_search_entry.grid(row=0,column=0,padx=(0,5),pady=5)


    #define registration table columns
    registration_columns = ("registration_id","student_id","student_name","department","course_code","course_name","semester","academic_year","registration_date")
    registration_table =  ttk.Treeview(registration_table_frame,columns=registration_columns,show="headings",height=10,takefocus=False)
    registration_table.tag_configure(
         "oddrow",
         background=table_colors["light"]["background"],
         foreground=table_colors["light"]["foreground"]
    )
    registration_table.tag_configure(
         "evenrow",
         background=table_colors["light"]["alternate"],
         foreground=table_colors["light"]["foreground"]

    )

    #set column headings
    registration_table.heading("registration_id",text="Registration ID")
    registration_table.heading("student_id",text="Student ID")
    registration_table.heading("student_name",text="Student Name")
    registration_table.heading("department",text="Department")
    registration_table.heading("course_code",text="Course Code")
    registration_table.heading("course_name",text="Course Name")
    registration_table.heading("semester",text="Semester")
    registration_table.heading("academic_year",text="Academic Year")
    registration_table.heading("registration_date",text="Registration Date")

    #set column widths
    for column in registration_columns:
        registration_table.column(column,width=115)
        
    registration_table.grid(row=2,column=0,columnspan=3,padx=10,pady=10,sticky="nsew")

    # load registration from mysql database
    def load_registration_from_database():
        cursor=None
        try:
            cursor = connection.cursor()
            query = """
                    SELECT 
                        r.registration_id,
                        r.student_id,
                        s.full_name,
                        s.department,
                        r.course_code,
                        c.course_name,
                        r.semester,
                        r.academic_year,
                        DATE(r.registration_date, 'localtime') AS registration_date
                    FROM registrations r 
                    JOIN students s ON
                    r.student_id = s.student_id
                    JOIN courses c ON 
                    r.course_code = c.course_code
                """
            cursor.execute(query)
            records = cursor.fetchall()

            for registration in registration_table.get_children():
                registration_table.delete(registration)
            for index, record in enumerate(records):
                tag = "oddrow" if index % 2 == 0 else "evenrow"
                registration_table.insert("","end",values=record,tags=(tag,))
            
        except Exception as e:
            messagebox.showerror("Database Error",str(e))
        finally:
                if cursor is not None:
                    cursor.close()
    load_registration_from_database()


    #vertical scroll bar
    registration_scrollbar = ttk.Scrollbar(registration_table_frame,orient="vertical",command=registration_table.yview,style="Vertical.TScrollbar")
    registration_table.configure(yscrollcommand=registration_scrollbar.set)
    registration_scrollbar.grid(row=2,column=1,sticky="ns")

    #horizontal scroll bar
    registration_horizontal_scrollbar = ttk.Scrollbar(registration_table_frame,orient="horizontal",command=registration_table.xview)
    registration_table.configure(xscrollcommand=registration_horizontal_scrollbar.set) 
    registration_horizontal_scrollbar.grid(row=3,column=0,sticky="ew")

    #function to search registration
    def search_registration():
        search_value = registration_search_entry.get().strip().lower()
        if search_value == "":
            messagebox.showwarning(
                "Empty Search",
                "Please enter a Student ID or Course Code."
            )
            return
        

         #search all registrations in mysql
        cursor=None
        try:
                cursor = connection.cursor()
                query = """
                            SELECT 
                                r.registration_id,
                                r.student_id,
                                s.full_name,
                                s.department,
                                r.course_code,
                                c.course_name,
                                r.semester,
                                r.academic_year,
                                DATE(r.registration_date, 'localtime') AS registration_date
                                FROM registrations r 
                                JOIN students s ON
                                r.student_id = s.student_id
                                JOIN courses c ON 
                                r.course_code = c.course_code
                                WHERE 
                                LOWER(r.student_id) LIKE ?
                                OR
                                LOWER(r.course_code) LIKE ?
                            """
                search_pattern = "%" + search_value + "%"
                cursor.execute(query,(search_pattern,search_pattern))
                records = cursor.fetchall()
                
                #clear  existing records
                for item in registration_table.get_children():
                    registration_table.delete(item)

                for record in records:
                    registration_table.insert(
                        "",
                        "end",
                        values=record
                    )
                if not records:
                    messagebox.showinfo(
                        "Not Found",
                        "No matching registration was found."
                    )
        except Exception as e:
                messagebox.showerror(
                    "Database Error",str(e)
                )
        finally:
                if cursor is not None:
                    cursor.close()
    #function to clear registration search
    def clear_registration_search():
        registration_search_entry.delete(0,"end")
        load_registration_from_database()



    #cancle registation 
    def cancel_registration():
        selected_item = registration_table.selection()
        if not selected_item:
            messagebox.showwarning(
                "Warning",
                "Please select a registration to cancel."
            )
            return
        confirm = messagebox.askyesno(
            "Confirm Cancellation",
            "Are you sure you want to cancel this registration?"
        )
        if confirm:
            cursor=None
            try:
                #get the selected registration id
                values = registration_table.item(selected_item[0],"values")
                registration_id = values[0]
                #delete registration from mysql
                cursor = connection.cursor()
                query = """
                            DELETE FROM registrations WHERE registration_id = ?
                        """
                cursor.execute(query,(registration_id,))
                connection.commit()
                
                #refresh registration table
                load_registration_from_database()

                messagebox.showinfo(
                    "Success",
                    "Registration cancelled successfully!"
                )
            except Exception as e:
                connection.rollback()
                messagebox.showerror(
                    "Database Error",str(e)
                )
            finally:
                    if cursor is not None:
                        cursor.close()

    search_registration_button = ctk.CTkButton(registration_search_frame,
                                               text="Search",
                                               command=search_registration,
                                               width=100,
                                               height=35,
                                               corner_radius=8,
                                               font=("Arial",13,"bold"),
                                               fg_color="#1D65A6",
                                               hover_color="#174D80"
                                               )
    search_registration_button.grid(row=0,column=1,padx=5,pady=5) 

    clear_registration_search_button = ctk.CTkButton(
        registration_search_frame,
        text="Clear Search",
        command=clear_registration_search,
        width=110,
        height=35,
        corner_radius=8,
        font=("Arial",13,"bold"),
        fg_color="#64748B",
        hover_color="#475569"
    )           
    clear_registration_search_button.grid(row=0,column=2,padx=5,pady=5)






    #function to register a student for a course
    def register_student():
        #get selected information
        selected_student = student_combo.get()
        selected_course = course_combo.get()
        semester = semester_combo.get()
        academic_year = academic_year_entry.get().strip()
        

        #check student selection
        if selected_student == "Select Student" or selected_student == "No students available":
            messagebox.showwarning(
                "Missing Student",
                "Please select a student.")
            return
        #check course selection
        if selected_course == "Select Course" or selected_course == "No courses available":
            messagebox.showwarning(
                "Missing Course",
                "Please select a course.")
            return
        #check academic year
        if academic_year == "":
            messagebox.showwarning(
                "Missing Information",
                "Please enter the academic year"
            )
            return
        #validate academic year format
        if (
                    len(academic_year) !=9
                    or academic_year[4] != "/"
                    or not academic_year[:4].isdigit()
                    or not academic_year[5:].isdigit()
                    or int(academic_year[5:]) != int(academic_year[:4]) + 1
                ):
                    messagebox.showwarning(
                        "Invalid Academic Year",
                        "Please select a valid academic year." 
                    )
                    return
                
        #extract student and course code
        student_id = selected_student.split("-",1)[0].strip()
        course_code = selected_course.split("-",1)[0].strip()

        #find student information
        student_info = None

        for item in student_table.get_children():
            values = student_table.item(item,"values")
            if values[0] == student_id:
                student_info = values
                break
        #find course information
        course_info = None
        for item in course_table.get_children():
            values = course_table.item(item,"values")
            if values[0] == course_code:
                course_info = values
                break
        if student_info is None or course_info is None:
            messagebox.showwarning(
                "Record Not Found",
                "The selected student or course is no longer available."

            )
            return
        #check for duplicate registration in SQLite database
        cursor = None
        try:
            cursor = connection.cursor()
            cursor.execute(
                """
                            SELECT registration_id FROM registrations
                            WHERE student_id = ?
                            AND course_code = ?
                            AND semester = ?
                            AND academic_year = ?
                """,
                (student_id,course_code,semester,academic_year)
            )
            if cursor.fetchone():
                messagebox.showwarning(
                    "Duplicate Registration",
                    "This student is already registered for this course in this semester and academic year."
                )
                return
        finally:
             if cursor is not None:
                  cursor.close()
        #save registration to mysql
        cursor=None
        try:
            cursor = connection.cursor()
            query = """
                        INSERT INTO registrations (student_id,course_code,semester,academic_year)VALUES(?,?,?,?)
                    """
            values = (
                student_id,
                course_code,
                semester,
                academic_year
            )
            cursor.execute(query,values)
            connection.commit()
            
            load_registration_from_database()
            messagebox.showinfo(
                "Success",
                "Student registered successfully!"
            )
            academic_year_entry.set(f"{current_academic_year}/{current_academic_year + 1}")
        except Exception as e:
            connection.rollback()
            if "Duplicate entry" in str(e):
                messagebox.showwarning(
                    "Duplicate Registration",
                    "This student is already registered for this course in this semester and academic year."
                )
            else:
                messagebox.showerror("Database Error",str(e))
        finally:
                if cursor is not None:
                    cursor.close()


    #register button
    registration_buttons_frame = ctk.CTkFrame(registration_form,fg_color="transparent")
    registration_buttons_frame.grid(row=5,column=0,columnspan=2,padx=10,pady=20)

    register_button = ctk.CTkButton(registration_buttons_frame,
                                    text="Register Student",
                                    command=register_student,
                                    width=150,
                                    height=40,
                                    corner_radius=8,
                                    font=("Arial",13,"bold"),
                                    fg_color="#1D65A6",
                                    hover_color="#174D80"
                                    )
    register_button.grid(row=0,column=0,padx=5,pady=5)

    cancel_registration_button = ctk.CTkButton(
         registration_buttons_frame,
         text="Cancel Registration",
         command=cancel_registration,
         width=150,
         height=40,
         corner_radius=8,
         font=("Arial",13,"bold"),
         fg_color="#C74747",
         hover_color="#9F3333"
    )
    cancel_registration_button.grid(row=0,column=1,padx=5,pady=5)
            

    #close databse connection when application closes
    def close_application():
        if connection:
            connection.close()
        app.destroy()
    app.protocol("WM_DELETE_WINDOW",close_application)





    return app