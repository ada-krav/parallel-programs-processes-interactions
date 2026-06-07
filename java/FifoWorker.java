import java.io.*;
import java.util.concurrent.*;

public class FifoWorker {

    static class WorkerTask implements Runnable {

        @Override
        public void run() {

            try {

                BufferedReader reader = new BufferedReader(
                        new FileReader(
                                "../shared/py_to_java"));

                PrintWriter writer = new PrintWriter(
                        new FileWriter(
                                "../shared/java_to_py"),
                        true);

                String number = reader.readLine();

                System.out.println(
                        "Received number: " + number);

                writer.println(number);

                reader.close();
                writer.close();

            } catch (Exception e) {

                e.printStackTrace();
            }
        }
    }

    public static void main(String[] args)
            throws Exception {

        ExecutorService executor = Executors.newSingleThreadExecutor();

        System.out.println(
                "Java FIFO worker waiting...");

        executor.submit(
                new WorkerTask());

        executor.shutdown();

        executor.awaitTermination(
                5,
                TimeUnit.MINUTES);
    }
}