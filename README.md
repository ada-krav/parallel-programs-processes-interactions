
## Deadlock та Race Condition

File **deadlock_and_race_condition_demonstration.py** contains demonstration how trying to fix race condition can bring forward deadlock issue and how to avoid them both
To run
```bash
python deadlock_and_race_condition_demonstration.py
```

Keep in mind that file will demonstrate 3 variants with deadlock being the last one, so it will get stuck indefinitely

## Data transfer between processes of various kinds


For the main process Python multiprocessing framework was chosen.
Fro the secondary process Java ExecutorService was chosen.

The main process generates a random number, transfers it to the secondary process, where the number is logged and returned back to the sender.

Three different data transfer methods were implemented and analyzed:

1. TCP Socket (Message Passing)
2. Shared File (Shared Storage)
3. FIFO Named Pipe (Inter-Process Communication)

---

## Architecture

### Main Process (Python)

Responsibilities:

- Generate a random number
- Transfer the number
- Receive the response
- Measure round-trip communication time

Framework used:

```python
multiprocessing
```

### Secondary Process (Java)

Responsibilities:

- Receive data
- Log the received value
- Send the value back

Framework used:

```java
ExecutorService
```

---

## TCP Socket (Message Passing)

## Description

The Python process acts as a TCP client and the Java process acts as a TCP server.

Communication is performed using a localhost network socket.

### Advantages

- Fast communication
- Standard distributed systems approach
- Easily scalable to multiple machines

### Disadvantages

- Requires serialization/deserialization
- Network stack overhead

### Measured Result

```text
Generated number: 527
Returned number: 527
Round trip time: 1.537 ms
```

---

## Shared File (Shared Storage)

### Advantages

- Files can act as logging tools
- Language independent

### Disadvantages

- Slow disk I/O operations
- File synchronization overhead
- Requires polling

### Measured Result

```text
Generated number: 126
Returned number: 126
Round-trip time: 1231.918 ms
```

---

## FIFO Named Pipe (Inter-Process Communication)

A FIFO (First-In-First-Out) pipe is used as an operating-system-level communication channel.
The operating system keeps the data in a memory buffer, there is no permanent storage unlike in shared storage.

Two pipes are created:

```text
py_to_java
java_to_py
```

### Advantages

- No disk storage required
- Faster than file-based communication

### Disadvantages

- Works only on the same machine
- Blocking operations may cause deadlocks
- Platform dependent

### Measured Result

```text
Generated number: 608
Returned number: 608
Round-trip time: 12.446 ms
```

## Potential Problem Areas

### Race Conditions

A race condition may occur if two processes attempt to access shared resources simultaneously.

Example:

- Python writes data
- Java attempts to read before writing is complete

This issue is most likely in the Shared File approach.

---

## Deadlocks

A deadlock may occur when both processes wait indefinitely for each other.

Example for FIFO:

```text
Python waits for data
Java waits for data
```

Neither process can continue.

---

## Starvation

A process may wait excessively long for a resource because another process continuously occupies it.

This may happen in heavily loaded systems.

---

## Priority Inversion

A lower-priority process may block access to a resource needed by a higher-priority process.

Although not observed in this experiment, it is a common issue in concurrent systems.

---

# Conclusion

The TCP Socket implementation demonstrated the best performance.

Although socket communication uses the networking stack, localhost communication is highly optimized by the operating system, resulting in very low latency.

The FIFO implementation was slower than sockets but still significantly faster than file-based communication. Since FIFO pipes use kernel buffers instead of disk storage, they avoid expensive file system operations.

The Shared File approach showed the worst performance. The high communication time was caused by:

- Disk access operations
- File system synchronization
- Continuous polling for file availability

As a result, file-based communication is unsuitable for performance-critical applications.

