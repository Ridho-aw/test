namespace modul12_103082400024
{
    public partial class Form1 : Form
    {
        public Form1()
        {
            InitializeComponent();
        }

        public int CariNilaiPangkat(int a, int b)
        {
            if (b == 0) return 1;

            if (b < 0) return -1;

            if (b > 10 || a > 100) return -2;

            try
            {
                int hasil = 1;
                for (int i = 0; i < b; i++)
                {
                    checked
                    {
                        hasil *= a;
                    }
                }
                return hasil;
            }
            catch (OverflowException)
            {
                return -3;
            }
        }


        private void textBox2_TextChanged(object sender, EventArgs e)
        {

        }

        private void Form1_Load(object sender, EventArgs e)
        {

        }

        private void label1_Click(object sender, EventArgs e)
        {

        }

        private void button1_Click(object sender, EventArgs e)
        {
            int inputA = int.Parse(textBox1.Text);
            int inputB = int.Parse(textBox2.Text);

            int hasil = CariNilaiPangkat(inputA, inputB);
            label1.Text = "Hasil: " + hasil.ToString();
        }
    }
}
