import java.nio.file.*;
import java.util.concurrent.*;

public class FileWorker {

    static class WorkerTask implements Runnable {

        @Override
        public void run() {

            try {

                Path request = Paths.get("../shared/request.txt");

                Path response = Paths.get("../shared/response.txt");

                while (!Files.exists(request)) {
                    Thread.sleep(10);
                }

                String number = Files.readString(request).trim();

                System.out.println(
                        "Received number: " + number);

                Files.writeString(
                        response,
                        number);

            } catch (Exception e) {

                e.printStackTrace();
            }
        }
    }

    public static void main(String[] args)
            throws Exception {

        ExecutorService executor = Executors.newSingleThreadExecutor();

        System.out.println(
                "Java file worker waiting...");

        executor.submit(
                new WorkerTask());

        executor.shutdown();

        executor.awaitTermination(
                5,
                TimeUnit.MINUTES);
    }
}