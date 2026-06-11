// File: StockApp.java

import javax.swing.*;
import java.awt.*;
import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;
import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.net.HttpURLConnection;
import java.net.URL;
import org.json.JSONObject; // This comes from the external library

public class StockApp extends JFrame {

    // --- GUI Components ---
    private JTextField symbolField;
    private JTextArea outputArea;
    private JButton getQuoteButton;
    private JLabel titleLabel;
    
    // --- Your personal API Key from Alpha Vantage ---
    // IMPORTANT: Replace "YOUR_API_KEY" with the key you received.
    private final String API_KEY = "772E9NHPHFTTNZT6";

    public StockApp() {
        // --- Basic Window Setup ---
        setTitle("Stock Quote Finder");
        setSize(500, 400);
        setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        setLocationRelativeTo(null); // Center the window

        // --- Main Container and Layout ---
        Container container = getContentPane();
        container.setLayout(new BorderLayout(10, 10));
        
        // --- Header Panel (North) ---
        JPanel headerPanel = new JPanel();
        headerPanel.setLayout(new FlowLayout(FlowLayout.CENTER, 10, 10));
        
        titleLabel = new JLabel("Enter Stock Symbol:");
        symbolField = new JTextField(10); // 10 columns wide
        getQuoteButton = new JButton("Get Quote");
        
        headerPanel.add(titleLabel);
        headerPanel.add(symbolField);
        headerPanel.add(getQuoteButton);
        
        // --- Output Area (Center) ---
        outputArea = new JTextArea();
        outputArea.setFont(new Font("Monospaced", Font.PLAIN, 14));
        outputArea.setEditable(false);
        outputArea.setMargin(new Insets(10, 10, 10, 10));
        JScrollPane scrollPane = new JScrollPane(outputArea); // Add scroll bars

        // --- Add components to the main container ---
        container.add(headerPanel, BorderLayout.NORTH);
        container.add(scrollPane, BorderLayout.CENTER);

        // --- Add Action Listener to the button ---
        getQuoteButton.addActionListener(new ActionListener() {
            @Override
            public void actionPerformed(ActionEvent e) {
                fetchAndDisplayStockData();
            }
        });
    }

    /**
     * Fetches the stock data from the API and displays it in the text area.
     */
    private void fetchAndDisplayStockData() {
        String symbol = symbolField.getText().trim().toUpperCase();
        if (symbol.isEmpty()) {
            outputArea.setText("Please enter a stock symbol.");
            return;
        }

        // Show a "loading" message
        outputArea.setText("Fetching data for " + symbol + "...");

        // Use a background thread to prevent the GUI from freezing during the network request
        new Thread(() -> {
            try {
                // Construct the API URL
                String apiUrl = "https://www.alphavantage.co/query?function=GLOBAL_QUOTE&symbol=" + symbol + "&apikey=" + API_KEY;
                
                // Make the HTTP request
                URL url = new URL(apiUrl);
                HttpURLConnection conn = (HttpURLConnection) url.openConnection();
                conn.setRequestMethod("GET");

                // Read the response
                BufferedReader reader = new BufferedReader(new InputStreamReader(conn.getInputStream()));
                StringBuilder response = new StringBuilder();
                String line;
                while ((line = reader.readLine()) != null) {
                    response.append(line);
                }
                reader.close();
                conn.disconnect();
                
                // Parse the JSON response and format the output
                // The response from the API looks something like this:
                // { "Global Quote": { "01. symbol": "IBM", "05. price": "143.5000", ... } }
                JSONObject jsonResponse = new JSONObject(response.toString());
                JSONObject globalQuote = jsonResponse.getJSONObject("Global Quote");

                String price = globalQuote.getString("05. price");
                String open = globalQuote.getString("02. open");
                String high = globalQuote.getString("03. high");
                String low = globalQuote.getString("04. low");
                String volume = globalQuote.getString("06. volume");
                String prevClose = globalQuote.getString("08. previous close");
                
                String formattedOutput = String.format(
                    "--- Quote for %s ---\n" +
                    "Price:          $%s\n" +
                    "Open:           $%s\n" +
                    "High:           $%s\n" +
                    "Low:            $%s\n" +
                    "Previous Close: $%s\n" +
                    "Volume:         %s\n",
                    symbol, price, open, high, low, prevClose, volume
                );

                // Update the GUI on the Event Dispatch Thread
                SwingUtilities.invokeLater(() -> outputArea.setText(formattedOutput));

            } catch (Exception e) {
                // Handle errors (e.g., invalid symbol, network issue)
                SwingUtilities.invokeLater(() -> outputArea.setText("Failed to fetch data.\n- Check the stock symbol.\n- Check your API key and internet connection."));
                e.printStackTrace(); // For debugging
            }
        }).start();
    }
    
    /**
     * The main method to run the application.
     */
    public static void main(String[] args) {
        SwingUtilities.invokeLater(() -> {
            new StockApp().setVisible(true);
        });
    }
}