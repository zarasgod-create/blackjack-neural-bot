class NeuralNetwork:
    def __init__(self, input_size, hidden_size, output_size):
        self.input_size = input_size
        self.hidden_size = hidden_size
        self.output_size = output_size
        self.weights_input_hidden = self.initialize_weights(input_size, hidden_size)
        self.weights_hidden_output = self.initialize_weights(hidden_size, output_size)

    def initialize_weights(self, input_size, output_size):
        return np.random.rand(input_size, output_size) * 0.01

    def forward(self, x):
        self.hidden_layer_activation = np.dot(x, self.weights_input_hidden)
        self.hidden_layer_output = self.sigmoid(self.hidden_layer_activation)
        self.output_layer_activation = np.dot(self.hidden_layer_output, self.weights_hidden_output)
        output = self.sigmoid(self.output_layer_activation)
        return output

    def sigmoid(self, x):
        return 1 / (1 + np.exp(-x))

    def train(self, x, y, epochs, learning_rate):
        for _ in range(epochs):
            output = self.forward(x)
            error = y - output
            d_output = error * self.sigmoid_derivative(output)
            error_hidden_layer = d_output.dot(self.weights_hidden_output.T)
            d_hidden_layer = error_hidden_layer * self.sigmoid_derivative(self.hidden_layer_output)

            self.weights_hidden_output += self.hidden_layer_output.T.dot(d_output) * learning_rate
            self.weights_input_hidden += x.T.dot(d_hidden_layer) * learning_rate

    def sigmoid_derivative(self, x):
        return x * (1 - x)

    def predict(self, x):
        return self.forward(x)

    def save_model(self, file_path):
        np.savez(file_path, weights_input_hidden=self.weights_input_hidden, weights_hidden_output=self.weights_hidden_output)

    def load_model(self, file_path):
        data = np.load(file_path)
        self.weights_input_hidden = data['weights_input_hidden']
        self.weights_hidden_output = data['weights_hidden_output']