from airflow.sdk import dag, task


@dag(
        dag_id = "versioned_dag",

)
def versioned_dag():

    @task.python
    def first_task():
        print("this is the first task ")
        

    @task.python
    def second_task():
        print("this is the second task ")


    @task.python
    def third_task():
        print("this is the third task . dag complete ")

    @task.python
    def versioned_task():
        print("this is the versioned task. dag version 2.0  ")    
    

    # defining task dependencies
    first = first_task()
    second = second_task()
    third = third_task()
    version = versioned_task()


    first >> second >> third >> version

#instantiating the DAG
versioned_dag()
            
            
