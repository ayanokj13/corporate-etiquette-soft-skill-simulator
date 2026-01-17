# Use a lightweight Java image
FROM eclipse-temurin:17-jdk-alpine

# Set the working directory inside the container
WORKDIR /app

# Copy Maven files first to cache dependencies (Makes builds faster)
COPY .mvn/ .mvn
COPY mvnw pom.xml ./
RUN ./mvnw dependency:go-offline

# Copy the actual source code
COPY src ./src

# Build the app
RUN ./mvnw clean package -DskipTests

# Run the app (Using wildcard * to find the jar automatically)
CMD ["java", "-jar", "target/*.jar"]