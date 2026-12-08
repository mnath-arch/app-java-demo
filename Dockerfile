FROM maven:3.10.2-eclipse-temurin-17 AS build

WORKDIR /app

# Copy the Maven project files into the container
COPY . .

# Build the Maven project
RUN mvn -B -DskipTests clean package dependency:copy-dependencies

# Use a smaller image for deployment
FROM eclipse-temurin:17-jre

# Set the working directory inside the container
WORKDIR /app

# Copy the built artifact from the build stage
COPY --from=build /app/target/endor-java-webapp-demo.jar .
COPY --from=build /app/target/dependency dependency/

# Expose any necessary ports
EXPOSE 443

# Set the command to run your application
CMD ["java", "-jar", "endor-java-webapp-demo.jar"]
