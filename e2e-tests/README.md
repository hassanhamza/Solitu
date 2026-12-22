# End-to-end tests

This folder contains end-to-end tests for Solitu.
It requires the different services to be running as HTTP services.

Steps:
1. [Install solitu](https://hassanhamza.github.io/Solitu/installation/)
2. Run services, e.g., using `docker-compose`:
    ```sh
   docker-compose up --build -d 
   ```
   Note that these might take some time to build for the first time.
   
3. Install the e2e-tests framework, preferably in a virtual environment:
   ```sh
   pip install -r requirements.txt
   ```
4. Run tests:
   ```
   pytest
   ```

See more information on [Solitu's documentation on E2E tests](https://hassanhamza.github.io/Solitu/development/#end-to-end-tests).
