import java.io.*;
import java.net.*;
import java.util.concurrent.*;

public class SocketWorker {

    static class WorkerTask implements Runnable {

        private final Socket socket;

        WorkerTask(Socket socket) {
            this.socket = socket;
        }

        @Override
        public void run() {

            try {

                BufferedReader in = new BufferedReader(
                        new InputStreamReader(
                                socket.getInputStream()));

                PrintWriter out = new PrintWriter(
                        socket.getOutputStream(),
                        true);

                String number = in.readLine();

                System.out.println(
                        "Received number: " + number);

                out.println(number);

                socket.close();

            } catch (Exception e) {

                e.printStackTrace();
            }
        }
    }

    public static void main(String[] args)
            throws Exception {

        ServerSocket server = new ServerSocket(5000); // port as one python uses

        ExecutorService executor = Executors.newSingleThreadExecutor();

        System.out.println(
                "Java is waiting...");

        while (true) {

            Socket socket = server.accept();

            executor.submit(
                    new WorkerTask(socket));
        }
    }
}