
from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.utils.dates import days_ago
from datetime import timedelta

default_args = {
    'owner': 'airflow',
    'email': ['snehaajetrao9@gmail.com'],
    'email_on_failure': True,
    'email_on_retry': False,
    'retries': 0,
    'retry_delay': timedelta(minutes=1),
}

with DAG(
    dag_id='order_monitor_dag',
    default_args=default_args,
    schedule_interval='@hourly',
    start_date=days_ago(1),
    catchup=False,
) as dag:

    dbt_run = BashOperator(
        task_id='run_dbt_models',
        bash_command='source "/Users/snehaajetrao/Documents/Project/airflow_venv_39/bin/activate" && cd "/Users/snehaajetrao/Documents/Project/Ecommerce_Project_Tutorial" && dbt run',
    )

    check_orders = BashOperator(
        task_id='check_delayed_orders',
        bash_command='source "/Users/snehaajetrao/Documents/Project/airflow_venv_39/bin/activate" && cd "/Users/snehaajetrao/Documents/Project/Ecommerce_Project_Tutorial" && dbt run',
    )

    dbt_run >> check_orders
