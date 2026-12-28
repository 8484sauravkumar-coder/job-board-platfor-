class Job:
    def __init__(self, job_id, title, company, salary):
        self.job_id = job_id
        self.title = title
        self.company = company
        self.salary = salary

    def display_job(self):
        print("Job ID:", self.job_id)
        print("Job Title:", self.title)
        print("Company:", self.company)
        print("Salary:", self.salary)
        print("----------------------")


class JobBoard:
    def __init__(self):
        self.jobs = []

    def add_job(self, job):
        self.jobs.append(job)

    def show_jobs(self):
        print("\nAvailable Jobs:")
        for job in self.jobs:
            job.display_job()


# Creating JobBoard object
board = JobBoard()

# Creating Job objects
job1 = Job(1, "Python Developer", "Google", 50000)
job2 = Job(2, "Web Developer", "Microsoft", 40000)
job3 = Job(3, "Data Analyst", "Amazon", 60000)

# Adding jobs
board.add_job(job1)
board.add_job(job2)
board.add_job(job3)

# Displaying jobs
print("===== JOB BOARD PLATFORM =====")
board.show_jobs()