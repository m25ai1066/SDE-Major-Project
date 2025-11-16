import great_expectations as gx

import os

import logging

from great_expectations.checkpoint.types.checkpoint_result import CheckpointResult



# -----------------------------------------------------------------------------

# 1. Configuration and Setup

# -----------------------------------------------------------------------------



# Set up basic logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')



# Define paths (assuming the script is run from the project root)

CONTEXT_ROOT_DIR = "./great_expectations"

CHECKPOINT_NAME = "my_data_checkpoint"



# Ensure the Great Expectations context directory exists

if not os.path.isdir(CONTEXT_ROOT_DIR):

    logging.error(f"Great Expectations context directory not found at {CONTEXT_ROOT_DIR}.")

    logging.error("Please run 'great_expectations init' first.")

    # In a real pipeline, this would raise an exception to fail the DAG.

    exit(1)



# -----------------------------------------------------------------------------

# 2. Core Validation Logic

# -----------------------------------------------------------------------------



def run_data_quality_checkpoint() -> CheckpointResult:

    """

    Loads the GX DataContext and executes the configured Checkpoint.



    This function simulates the task that would be called by the Orchestrator

    (e.g., an Airflow Operator or Prefect Task) to initiate the validation step.

    """

    logging.info("Loading Great Expectations DataContext...")

    try:

        # Load the existing Data Context

        context = gx.data_context.DataContext(context_root_dir=CONTEXT_ROOT_DIR)



        logging.info(f"Executing Checkpoint: {CHECKPOINT_NAME}")

        # Run the checkpoint, which executes the validation and the action list

        # (e.g., saving results, building Data Docs, sending notifications).

        checkpoint_result = context.run_checkpoint(

            checkpoint_name=CHECKPOINT_NAME

        )



        return checkpoint_result



    except Exception as e:

        logging.error(f"An error occurred during GX checkpoint execution: {e}")

        # Re-raise the exception for the orchestrator to catch and manage failure

        raise e



# -----------------------------------------------------------------------------

# 3. Main Execution and Result Handling

# -----------------------------------------------------------------------------



if __name__ == "__main__":

    try:

        result = run_data_quality_checkpoint()



        if not result.success:

            logging.error("-" * 50)

            logging.error("DATA QUALITY CHECK FAILED!")

            logging.error("-" * 50)

            # Find the first failing validation and report its details

            for validation_result_id, validation_result in result.run_results.items():

                if not validation_result.success:

                    logging.error(f"Failure details (Validation ID: {validation_result_id}):")

                    # In a real scenario, you'd parse validation_result.results for details

                    logging.error("Check Data Docs for detailed failure report.")

                    break # Stop after finding the first failure



            # Exit with a non-zero status code to signal failure to the pipeline/shell

            exit(1)

        else:

            logging.info("-" * 50)

            logging.info("DATA QUALITY CHECK SUCCEEDED! Data is safe to proceed.")

            logging.info("-" * 50)

            # You can add logic here to trigger the next step in the ETL/ELT pipeline

            exit(0)



    except Exception as e:

        # Catches the exception raised from run_data_quality_checkpoint

        logging.critical("CRITICAL: Pipeline failed due to unhandled exception in DQ check.")

        exit(1)