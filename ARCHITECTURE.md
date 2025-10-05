# LivestockGuard - System Architecture

## High-Level Architecture Overview

```mermaid
graph TB
    subgraph "Client Layer"
        A[Web Browser]
    end

    subgraph "Presentation Layer"
        B[HTML Templates]
        C[CSS Styling]
        D[JavaScript]
    end

    subgraph "Application Layer"
        E[Flask Web Server]
        F[Route Handlers]
        G[Session Management]
        H[Authentication]
    end

    subgraph "Business Logic Layer"
        I[User Management]
        J[Farm Management]
        K[Protocol Management]
        L[Training Management]
        M[Alert System]
        N[Admin Functions]
    end

    subgraph "Data Layer"
        O[SQLite Database]
        P[Users Table]
        Q[Farms Table]
        R[Protocols Table]
        S[Training Modules Table]
        T[Alerts Table]
    end

    A --> B
    A --> C
    A --> D
    B --> E
    C --> E
    D --> E
    E --> F
    E --> G
    E --> H
    F --> I
    F --> J
    F --> K
    F --> L
    F --> M
    F --> N
    I --> O
    J --> O
    K --> O
    L --> O
    M --> O
    N --> O
    O --> P
    O --> Q
    O --> R
    O --> S
    O --> T

    style A fill:#4CAF50
    style B fill:#2196F3
    style C fill:#2196F3
    style D fill:#2196F3
    style E fill:#FF9800
    style F fill:#FF9800
    style G fill:#FF9800
    style H fill:#FF9800
    style I fill:#9C27B0
    style J fill:#9C27B0
    style K fill:#9C27B0
    style L fill:#9C27B0
    style M fill:#9C27B0
    style N fill:#9C27B0
    style O fill:#F44336
    style P fill:#F44336
    style Q fill:#F44336
    style R fill:#F44336
    style S fill:#F44336
    style T fill:#F44336
```

## Component Architecture

### 1. Client Layer
The client layer consists of standard web browsers that render the application interface.

### 2. Presentation Layer
- **HTML Templates**: Jinja2 templates that define the structure of web pages
- **CSS Styling**: Advanced styling with glass morphism effects and animations
- **JavaScript**: Client-side interactivity and API calls

### 3. Application Layer
- **Flask Web Server**: Core web framework handling HTTP requests
- **Route Handlers**: URL routing and request processing
- **Session Management**: User session handling and state management
- **Authentication**: User authentication and authorization

### 4. Business Logic Layer
- **User Management**: Registration, login, profile management
- **Farm Management**: CRUD operations for farm entities
- **Protocol Management**: Biosecurity protocol handling
- **Training Management**: Training module delivery and tracking
- **Alert System**: Notification generation and management
- **Admin Functions**: Administrative capabilities and reporting

### 5. Data Layer
- **SQLite Database**: Lightweight database for data persistence
- **Users Table**: User account information
- **Farms Table**: Farm entity data
- **Protocols Table**: Biosecurity protocol information
- **Training Modules Table**: Educational content
- **Alerts Table**: Notification data

## Data Flow Architecture

```mermaid
sequenceDiagram
    participant User
    participant Browser
    participant Flask
    participant Database

    User->>Browser: Navigate to URL
    Browser->>Flask: HTTP Request
    Flask->>Flask: Route Processing
    Flask->>Database: Query Data
    Database-->>Flask: Return Data
    Flask->>Flask: Template Rendering
    Flask-->>Browser: HTML Response
    Browser->>User: Render Page

    User->>Browser: Submit Form
    Browser->>Flask: POST Request
    Flask->>Flask: Validate Input
    Flask->>Database: Update Data
    Database-->>Flask: Confirm Update
    Flask-->>Browser: Redirect Response
    Browser->>User: Show Result
```

## Database Schema Relationships

```mermaid
erDiagram
    USERS ||--o{ FARMS : "owns"
    USERS ||--o{ ALERTS : "receives"
    USERS }|--|| ROLES : "has"
    
    USERS {
        int id PK
        string name
        string email
        string password_hash
        string role
        string admin_name
        datetime created_at
        datetime updated_at
    }
    
    FARMS {
        int id PK
        int user_id FK
        string name
        string location
        string farm_type
        int livestock_count
        datetime created_at
    }
    
    PROTOCOLS {
        int id PK
        string title
        text description
        string category
        string priority
        text steps
        datetime created_at
    }
    
    TRAINING_MODULES {
        int id PK
        string title
        text description
        text content
        int duration
        string category
        datetime created_at
    }
    
    ALERTS {
        int id PK
        int user_id FK
        string title
        text message
        string type
        boolean is_read
        datetime created_at
    }
    
    ROLES {
        string role_name PK
        text permissions
    }
```

## Module Dependencies

```mermaid
graph TD
    A[app.py] --> B[Flask Framework]
    A --> C[Werkzeug]
    A --> D[SQLite3]
    A --> E[functools]
    A --> F[os]
    A --> G[datetime]
    A --> H[secrets]
    
    B --> B1[Jinja2]
    B --> B2[itsdangerous]
    B --> B3[click]
    
    C --> C1[MarkupSafe]
    
    A --> I[templates]
    A --> J[static]
    
    I --> I1[base.html]
    I --> I2[index.html]
    I --> I3[auth]
    I --> I4[dashboard]
    
    J --> J1[css]
    J --> J2[js]
    
    J1 --> J11[main.css]
    J2 --> J21[main.js]
```

## Security Architecture

```mermaid
graph LR
    A[User Request] --> B{Authentication Check}
    B -->|Unauthenticated| C[Redirect to Login]
    B -->|Authenticated| D{Authorization Check}
    D -->|Authorized| E[Process Request]
    D -->|Unauthorized| F[Access Denied]
    E --> G[Database Access]
    G --> H[Return Response]
    
    subgraph "Security Layers"
        B
        D
    end
    
    style A fill:#4CAF50
    style C fill:#FFCDD2
    style F fill:#FFCDD2
    style E fill:#2196F3
    style G fill:#FF9800
    style H fill:#4CAF50
```

## Scalability Considerations

### Current Architecture (Single Server)
- Suitable for small to medium deployments
- SQLite database for simplicity
- Single Flask instance

### Future Scalability Options
1. **Database Upgrade**: Migrate from SQLite to PostgreSQL or MySQL
2. **Load Balancing**: Deploy multiple Flask instances behind a load balancer
3. **Caching**: Implement Redis for session storage and caching
4. **Microservices**: Split functionality into separate services
5. **CDN**: Use content delivery networks for static assets

## Deployment Architecture

```mermaid
graph TB
    subgraph "Production Environment"
        A[Load Balancer]
        B[Web Server 1]
        C[Web Server 2]
        D[Web Server N]
        E[Database Server]
        F[Cache Server]
        G[File Storage]
    end
    
    A --> B
    A --> C
    A --> D
    B --> E
    B --> F
    B --> G
    C --> E
    C --> F
    C --> G
    D --> E
    D --> F
    D --> G
    
    style A fill:#FF9800
    style B fill:#2196F3
    style C fill:#2196F3
    style D fill:#2196F3
    style E fill:#F44336
    style F fill:#9C27B0
    style G fill:#4CAF50
```

This architecture documentation provides a comprehensive overview of the LivestockGuard system structure, data flow, and component relationships.