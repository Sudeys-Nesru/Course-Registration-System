from student_gui import create_app
app = create_app()
if app is not None:
    app.mainloop()