from student_gui import create_app
app = create_app()
app.iconbitmap("course_registration_icon.ico")
if app is not None:
    app.mainloop()