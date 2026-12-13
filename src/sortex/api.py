"""REST API for the SORTEX industrial sorting machine."""

from threading import RLock

from fastapi import FastAPI, HTTPException

from sortex.machine import SortingMachine
from sortex.schemas import (
    BatchConfiguration,
    CubeInput,
    SpeedConfiguration,
)


def create_app(machine: SortingMachine | None = None) -> FastAPI:
    """Create a SORTEX API application with an isolated machine."""

    # Create the FastAPI application.
    app = FastAPI(
        title="SORTEX Industrial Sorting API",
        description=(
            "REST API for industrial sorting simulation, "
            "production control and fault recovery."
        ),
        version="0.1.0",
    )

    # Use an existing machine or create a new machine instance.
    controller = machine if machine is not None else SortingMachine()

    # Store the machine in application state for future API tests.
    app.state.machine = controller

    # Protect the shared machine from overlapping API operations.
    lock = RLock()

    def machine_snapshot():
        """Return the current machine state."""

        return {
            "status": controller.get_status(),
            "running": controller.running,
            "paused": controller.paused,
            "completed": controller.completed,
            "speed": controller.speed,
            "statistics": controller.get_statistics(),
            "progress": controller.get_progress(),
            "fault": controller.get_fault_info(),
        }

    def ensure_no_fault():
        """Prevent selected operations while the machine is faulted."""

        if controller.get_status() == "FAULT":
            raise HTTPException(
                status_code=409,
                detail="Recover the machine before continuing.",
            )

    def ensure_operation_succeeded():
        """Report a hardware fault that occurred during an operation."""

        if controller.get_status() == "FAULT":
            raise HTTPException(
                status_code=503,
                detail=controller.get_fault_info(),
            )

    # ---------------------------------------------------------
    # General API endpoints
    # ---------------------------------------------------------

    @app.get("/", tags=["General"])
    def root():
        """Return general API information."""

        return {
            "name": "SORTEX Industrial Sorting API",
            "version": "0.1.0",
            "documentation": "/docs",
        }

    @app.get("/health", tags=["General"])
    def health():
        """Check whether the API server is responding."""

        return {"status": "healthy"}

    # ---------------------------------------------------------
    # Machine monitoring endpoints
    # ---------------------------------------------------------

    @app.get("/status", tags=["Monitoring"])
    def get_status():
        """Return the current machine state."""

        with lock:
            return machine_snapshot()

    @app.get("/statistics", tags=["Monitoring"])
    def get_statistics():
        """Return production counters."""

        with lock:
            return controller.get_statistics()

    @app.get("/progress", tags=["Monitoring"])
    def get_progress():
        """Return production batch progress."""

        with lock:
            return {
                "progress": controller.get_progress(),
                "status": controller.get_status(),
            }

    @app.get("/fault", tags=["Monitoring"])
    def get_fault():
        """Return machine fault information."""

        with lock:
            return controller.get_fault_info()

    # ---------------------------------------------------------
    # Configuration endpoints
    # ---------------------------------------------------------

    @app.post("/configure", tags=["Configuration"])
    def configure_batch(configuration: BatchConfiguration):
        """Configure production targets."""

        with lock:
            ensure_no_fault()

            try:
                controller.configure_batch(
                    configuration.red_target,
                    configuration.blue_target,
                )

            except RuntimeError as error:
                raise HTTPException(
                    status_code=409,
                    detail=str(error),
                ) from error

            except (TypeError, ValueError) as error:
                raise HTTPException(
                    status_code=422,
                    detail=str(error),
                ) from error

            return {
                "message": "Production batch configured.",
                "red_target": configuration.red_target,
                "blue_target": configuration.blue_target,
                "total_target": (
                    configuration.red_target
                    + configuration.blue_target
                ),
                "status": controller.get_status(),
            }

    @app.post("/speed", tags=["Configuration"])
    def set_speed(configuration: SpeedConfiguration):
        """Set the machine speed."""

        with lock:
            ensure_no_fault()
            controller.set_speed(configuration.speed)

            return {
                "message": "Machine speed updated.",
                "speed": controller.speed,
            }

    # ---------------------------------------------------------
    # Machine control endpoints
    # ---------------------------------------------------------

    @app.post("/start", tags=["Machine Control"])
    def start_machine():
        """Start the sorting machine."""

        with lock:
            ensure_no_fault()

            if controller.completed:
                raise HTTPException(
                    status_code=409,
                    detail="Configure a new batch or reset the machine.",
                )

            controller.start()
            ensure_operation_succeeded()

            return {
                "message": "Start requested.",
                "status": controller.get_status(),
            }

    @app.post("/stop", tags=["Machine Control"])
    def stop_machine():
        """Stop the sorting machine."""

        with lock:
            controller.stop()
            ensure_operation_succeeded()

            return {
                "message": "Stop requested.",
                "status": controller.get_status(),
            }

    @app.post("/pause", tags=["Machine Control"])
    def pause_machine():
        """Pause an active production batch."""

        with lock:
            ensure_no_fault()

            if not controller.running:
                raise HTTPException(
                    status_code=409,
                    detail="Machine must be running before pausing.",
                )

            controller.pause()
            ensure_operation_succeeded()

            return {
                "message": "Machine paused.",
                "status": controller.get_status(),
            }

    @app.post("/resume", tags=["Machine Control"])
    def resume_machine():
        """Resume a paused production batch."""

        with lock:
            ensure_no_fault()

            if not controller.paused:
                raise HTTPException(
                    status_code=409,
                    detail="Machine must be paused before resuming.",
                )

            controller.resume()
            ensure_operation_succeeded()

            return {
                "message": "Machine resumed.",
                "status": controller.get_status(),
            }

    @app.post("/sort", tags=["Production"])
    def sort_cube(cube: CubeInput):
        """Process a virtual cube."""

        with lock:
            ensure_no_fault()

            if not controller.running:
                raise HTTPException(
                    status_code=409,
                    detail="Machine must be running.",
                )

            result = controller.process_cube(cube.color)
            ensure_operation_succeeded()

            return {
                "result": result,
                "status": controller.get_status(),
                "statistics": controller.get_statistics(),
                "progress": controller.get_progress(),
            }

    @app.post("/recover", tags=["Fault Recovery"])
    def recover_machine():
        """Attempt controlled recovery from a machine fault."""

        with lock:
            if controller.get_status() != "FAULT":
                raise HTTPException(
                    status_code=409,
                    detail="Machine is not in a fault state.",
                )

            recovered = controller.recover()

            if not recovered:
                raise HTTPException(
                    status_code=503,
                    detail=controller.get_fault_info(),
                )

            return {
                "message": "Machine recovered.",
                "status": controller.get_status(),
                "fault": controller.get_fault_info(),
            }

    @app.post("/reset", tags=["Machine Control"])
    def reset_machine():
        """Reset the machine and production configuration."""

        with lock:
            controller.reset()
            ensure_operation_succeeded()

            return {
                "message": "Reset requested.",
                "status": controller.get_status(),
            }

    return app


# Application instance used by the Uvicorn web server.
app = create_app()
