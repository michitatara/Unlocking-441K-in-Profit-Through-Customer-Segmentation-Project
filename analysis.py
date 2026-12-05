#CIS 9557 - Assignment 2
###Section 1: Promotional Effectiveness###

#Step 1: import libraries
import pandas as pd #pandas lets us read, filter, and analyse tabular data.
import numpy as np #numpy provides mathematical functions such as square roots.
from scipy.stats import norm #scipy provides statistical functions, including normal distribution
from pathlib import Path #Path helps us locate files without hardcoding Windows paths

from sklearn.preprocessing import StandardScaler #standardise the four customer variables
from sklearn.cluster import KMeans #imports KMeans to group customers based on similaarities across
#all four variables
import matplotlib.pyplot as plt

#Step 2: Setup file paths
project_root = Path(__file__).resolve().parent.parent #file identifies the python file. parent moves up from 
#the code folder to the project folder. one parent takes us to the project root.

data_path = project_root / "data" / "aaa_clothing_experiment_data.csv" #Constructs the path to our original CSV file
output_path = project_root / "outputs" #defines the outputs folder where our results will be saved.
output_path.mkdir(parents=True, exist_ok=True) #creates the outputs folder if it doesn't exist

#Step 3: Load and inspect the data
df = pd.read_csv(data_path) #Read the csv and store its contents in a pandas Dataframe
print("\nDataset Overview") #Prints a heading in the terminal
print("\nFirst five rows:")
print(df.head()) #displays the first five rows to inspect the dataset
print("Dataset dimensions:", df.shape) #Print the number of rows and columns
print("\nMissing values:")
print(df.isnull().sum()) #Counts missing values and prints them in every column

required_columns = ["Treatment", "Purchased_30d"] #defines the two columns required for section 1
assert all(column in df.columns for column in required_columns) #checks that both required columns exist before proceeding
assert df[required_columns].notnull().all().all() #checks that neither required column contains missing values
assert df["Treatment"].isin([0, 1]).all() #checks that treatment assignment contains only 0's and 1's
assert df["Purchased_30d"].isin([0,1]).all() #confirms that purchase outcomes contains only 0's and 1's 

#Step 4: Separate treatment and control groups
treatment = df[df["Treatment"] == 1] #creates a dataframe with only customers assigned to receive the offer
control = df[df["Treatment"] == 0] #creates a dataframe containing only customers assigned to receive no offer

n_t = len(treatment) #Count customers assigned to a treatment
n_c = len(control) #Count customers assigned to control

x_t = treatment["Purchased_30d"].sum() #count treatment customers who purchased. Purchased_30d is binary,
#so summing counts the 1s
x_c = control["Purchased_30d"].sum() #count customers who purchased

p_t = float(treatment["Purchased_30d"].mean()) #Calculates the treatment purchase rate by taking the average
#of the binary purchase column
p_c = float(control["Purchased_30d"].mean()) #Calculates the control purchase rate by taking the average of the 
#binary purchase column

assert n_t > 0 and n_c > 0 #Confirms that both treatment and control groups contain customers
assert p_c > 0 #Ensures that the control purchase rate is not zero before calculating relative lift.
print("\nTreatment and Control Results") #Prints a heading in the terminal
print(f"Treatment customers: {n_t}")
print(f"Control customers: {n_c}")
print(f"Treatment purchases: {x_t}")
print(f"Control purchases: {x_c}")
print(f"Treatment purchase rate: {p_t * 100:.2f}%")
print(f"Control purchase rate: {p_c * 100:.2f}%")

#Step 5: Treatment Effect and Relative Lift
absolute_effect = p_t - p_c #calculates the absolute difference between treatment and control purchase rates
relative_lift = absolute_effect / p_c #calculates the relative increase in purchasing compared with the control group

print("\n Treatment Effect") #prints a heading in the terminal
print(f"Absolute treatment effect: {absolute_effect * 100:.2f} percentage points") #converts the absolute effect into 
#percentage points
print(f"Relative lift: {relative_lift * 100:.2f}%") #converts relative lift into a percentage

#Step 6: Calculate the two-proportion z-test
p_pooled = (x_t + x_c) / (n_t + n_c) #Combine both groups to calculate the pooled purchase rate.
#We use this pooled rate when testing the null hypothesis.

se_pooled = np.sqrt( #calculate the pooled standard error
    p_pooled * (1 - p_pooled) * (1 / n_t + 1 / n_c)
)

z_stat = absolute_effect / se_pooled #calculate the z statistic

p_value = 2 * norm.sf(abs(z_stat)) #calculate the two-sided p_value. sf is the survival function,
#equivalent to 1 - CDF

print("\nHypothesis Test") #prints a heading in the terminal
print(f"Z-statistic: {z_stat:.4f}")
print(f"Two-sided P-value: {p_value:.4f}")

#Step 7: Calculate the 95% Confidence Interval
se_unpooled = np.sqrt(
    (p_t * (1 - p_t) / n_t) + (p_c * (1 - p_c) / n_c)
) #Calculate the unpooled standard error. Unlike the hypothesis test, we use each group's individual rate.

z_critical = norm.ppf(.975)
#Find the critical z-value for a 95% confidence interval. This is approximately 1.96

lower_bound = absolute_effect - z_critical * se_unpooled #Calculate the lower confidence limit
upper_bound = absolute_effect + z_critical * se_unpooled #Calculate the upper confidence limit

print("\n95% Confidence Interval")
print(f"Lower bound: {lower_bound * 100:.2f} percentage points") #Converts the lower confidence 
#boundary into percentage points
print(f"Upper bound: {upper_bound * 100:.2f} percentage points") #Converts the upper confidence
#boundary into percentage points

#Step 8: Blanket Promotion Profitability. 

contribution_margin = 40 #contribution margin before applying the discount
discount = 10 #promotional discount paid on every qualifying purchase
eligible_customers = 50000 #total eligible customer population
campaigns_per_year = 12 #defines the number of comparable 30 day campaigns per year

profit_per_customer = ((contribution_margin - discount) * p_t) - (contribution_margin * p_c)
#calculates incremental profit per customer offered relative to no promotion

monthly_profit = eligible_customers * profit_per_customer #project profit for one 30_day campaign
annual_profit = monthly_profit * campaigns_per_year #project annual profit using 12 comparable campaigns

print("\nBlanket Promotion Profitability")
print(f"Profit per customer offered: ${profit_per_customer:.2f}") 
print(f"Monthly incremental profit: ${monthly_profit:,.0f}")
print(f"Annual incremental profit: ${annual_profit:,.0f}")

#Step 9: Create Exhibit
exhibit_1 = pd.DataFrame({ #create a pandas dataframe to organise all section 1 results
    "Metric": [ #defines the names of the metrics required for exhibit 1
        "Treatment group size",
        "Control group size",
        "Treatment purchase rate",
        "Control purchase rate",
        "Absolute treatment effect (pp)",
        "Relative lift (%)",
        "Two-sided p-value",
        "95% CI lower bound (pp)",
        "95% CI upper bound (pp)",
        "Profit per customer offered",
        "Monthly incremental profit",
        "Annual incremental profit"
    ],
    "Result":[ #inserts the calculated values corresponding to each metric
        n_t,
        n_c,
        f"{p_t * 100:.2f}%",
        f"{p_c * 100:.2f}%",
        f"{absolute_effect * 100:.2f}",
        f"{relative_lift * 100:.2f}",
        f"{p_value:.4f}",
        f"{lower_bound * 100:.2f}",
        f"{upper_bound * 100:.2f}",
        f"${profit_per_customer:.2f}",
        f"${monthly_profit:,.0f}",
        f"${annual_profit:,.0f}"
    ]
}) #completes the exhibit 1 results table

exhibit_1.to_csv(output_path / "exhibit_1_overall_results.csv", index = False) #Exports exhibit 1 
#as a csv file inside the outputs folder. 

print("\nExhibit 1: Overall Experiment Results ") #prints the exhibit title
print(exhibit_1.to_string(index=False)) #display the exhibit
print("\nSection 1 analysis completed successfully.") #Confirms that the section 1 script has finished running



###Section 2: Customer Segmentation ###
#Step 10: Select variables for customer segmentation

cluster_features = [
    "Age",
    "Annual_Income",
    "Apparel_Website_Visits",
    "Category_Spending"
] #defines the four customer characteristics used to create clusters

X = df[cluster_features].copy() #creates a separate dataframe containing only the four approved clustering variables
assert X.notnull().all().all() #Checks that none of the four clustering variables contain missing values
assert X.apply(lambda column: pd.api.types.is_numeric_dtype(column)).all() #confirms that all four clustering variables
#are numeric

print("\nSection 2: Customer Segmentation") #Prints a heading for section 2
print("\nClustering Variables: ") #Prints a heading for the selected variables
print(X.head()) #displays the first five customers and their four clustering characteristics

#Step 11: Examine the distribution

variable_summary = X.describe().T #Calculates the count, mean, standard deviation, minimum, quartiles, and maximum for 
#each variable.
variable_summary["skewness"] = X.skew() #Calculates skewness to help identify whether any variable has an asymmetric distribution

print("\nVariable Summary:") #prints a heading for descriptive statistics
print(variable_summary) #Displays the descriptive statistics for all four clustering variables. 

variable_summary.to_csv(output_path / "section_2_variable_summary.csv") #Saves the descriptive statistics to the outputs folder

#Step 12: Standardise clustering variables
scaler = StandardScaler() #Creates a standardization object that will transform each variable into 2 scores.

X_scaled = scaler.fit_transform(X) #calculates the mean and std dev from the full sample and standardises each variable
X_scaled = pd.DataFrame(X_scaled, columns=cluster_features, index=X.index)
#converts the standardised NumPy array back into a Dataframe with the original column and row indexes.
print("\nStandardized Variable Summary:") #Prints a heading for the standardized variables.
print(X_scaled.describe().round(2)) #Displays the standardised variables to check that their means are 0 and their std dev are 1

#Step 13: Estimate K means models using different numbers of clusters
inertia_values = [] #creates an empty list to store the inertia value for each K.
k_values = range(2,7) #defines the five cluster solutions to test: 2, 3, 4, 5, and 6

for k in k_values:#repeats the kmeans procedure for each value of k.
    kmeans = KMeans(n_clusters=k, n_init=20, random_state=42) 
    #creates a kmeans model with k clusters, 20 initialisations and a fixed random seed.
    kmeans.fit(X_scaled) #fits the model to the standardised customer data
    inertia_values.append(kmeans.inertia_) #stores the model's inertia, which measures the total within-cluster squared distance
    print(f"K = {k}, Inertia = {kmeans.inertia_:.2f}") #prints the inertia value for the current k

#Step 14: Create the elbow plot
elbow_results = pd.DataFrame({
    "Number of Clusters (K)": list(k_values),
    "Inertia": inertia_values
}) #creates a dataframe containing the tested K values and their corresponding inertia.

elbow_results.to_csv(output_path / "exhibit_2_elbow_results.csv", index=False) #saves the k and the inertia results to a csv file
plt.figure(figsize=(8, 5)) #creates a chart that is 8 inches wide and 5 inches tall.
plt.plot(list(k_values), inertia_values, marker="o") #plots the inertia values against a number of clusters using circular markers
plt.xlabel("Number of Clusters (K)") #labels the horizontal axis
plt.ylabel("Inertia (Within-Cluster Sum of Squares)") #labels the vertical axis. 
plt.title("Exhibit 2: K-Means Elbow Plot") #Gives the chart its exhibit number and descriptive title
plt.xticks(list(k_values)) #Ensures that each tested k value appears on the horizontal axis. 
plt.grid(True) #add gridlines to make the inertia values easier to compare
plt.tight_layout() #adjusts the chart spacing so labels and titles fit properly
plt.savefig(output_path / "exhibit_2_elbow_plot.png", dpi = 300)
#saves a high-resolution copy of exhibit 2 in the outputs folder
plt.show() #displays the elbow plot

###Section 2 ###

#Step 15: Select the final number of clusters
selected_k = 4 #Set selected_k to 4 based on elbow plot evidence where inertia drop flattens
if selected_k is not None: #runs the final clustering and profiling steps now that K is defined
    final_kmeans = KMeans(n_clusters=selected_k, n_init=20, random_state=42)
    #creates the final k-means model using 4 clusters and fixed random seed
    final_kmeans.fit(X_scaled) #fits the final model to the standardised customer data

    df["Cluster"] = final_kmeans.labels_ #Assigns each customer to their cluster ID (0 to 3)
    print(f"\nSelected number of clusters: {selected_k}") #prints the selected number of clusters
    print("\nCustomers per cluster:") #prints heading for cluster counts
    print(df["Cluster"].value_counts().sort_index()) #counts and displays customers assigned per cluster

cluster_names = { #creates a dictionary of descriptive segment names that we can reference later. 
    0: "Established High Spenders",
    1: "Young Frequent Browsers",
    2: "Older Affluent Low-Engagement",
    3: "Younger High_Engagement Shoppers"
}

#Step 16: Create the segment profile table 
if selected_k is not None: #checks that a final K value is selected before creating profiles
    cluster_counts = df["Cluster"].value_counts().sort_index() #counts number of customers in each cluster
    cluster_shares = (cluster_counts / len(df)) * 100 #calculates percentage share of full sample per cluster
    cluster_means = df.groupby("Cluster")[cluster_features].mean() #calculates average of original features per cluster

    segment_profiles = cluster_means.copy() #copies cluster means to build profile table
    segment_profiles.insert(0, "Customer Count", cluster_counts) #inserts total customer count per cluster
    segment_profiles.insert(1, "Customer Share (%)", cluster_shares) #inserts percentage share per cluster
    segment_profiles.insert(0, "Cluster", segment_profiles.index) #adds cluster number as explicit column
    segment_profiles = segment_profiles.reset_index(drop=True) #resets row index for clean display

    segment_profiles.insert( #add the descriptive name corresponding to each cluster number
        1,
        "Segment Name",
        segment_profiles["Cluster"].map(cluster_names)
    )

    print("\nExhibit 3: Customer Segment Profiles") #prints exhibit title
    print(segment_profiles.round(2).to_string(index=False)) #displays profile table rounded to 2 decimal places
    segment_profiles.to_csv(output_path / "exhibit_3_segment_profiles.csv", index=False) #exports profile table to CSV

# Step 17: Create the segment profile comparison chart

if selected_k is not None:  # Checks that a final K value has been selected.

    chart_data = X_scaled.copy()
    # Creates a copy of the standardized customer variables for the chart.
    chart_data["Cluster"] = df["Cluster"]
    # Adds each customer's assigned cluster number to the standardized data.
    standardised_profiles = chart_data.groupby("Cluster")[cluster_features].mean()
    # Calculates the average standardized value of each variable within each cluster.
    ax = standardised_profiles.plot(kind="bar", figsize=(13, 6))
    # Creates a grouped bar chart comparing the four customer characteristics across clusters.

    ax.axhline(y=0, color="black", linestyle="--")
    # Adds a horizontal reference line at zero, representing the overall sample average.
    ax.set_xlabel("Customer Segment")
    # Labels the horizontal axis.
    ax.set_ylabel("Average Standardized Value (Z-Score)")
    # Labels the vertical axis in standardized units.
    ax.set_title("Exhibit 4: Comparison of Standardized Customer Segment Profiles")
    # Adds the exhibit number and descriptive chart title.

    ax.set_xticklabels(
        [cluster_names[cluster_id] for cluster_id in standardised_profiles.index],
        rotation=20,
        ha="right"
    )
    # Replaces cluster numbers with the descriptive segment names.
    # Rotates the names slightly to make them easier to read.

    ax.legend(title="Customer Characteristics") # Adds a legend identifying the four customer variables.
    fig = ax.get_figure() # Retrieves the figure containing the chart.
    fig.tight_layout() # Adjusts spacing so that the chart title, axes, and segment names fit properly.
    fig.savefig(output_path / "exhibit_4_segment_profiles.png", dpi=300) # Saves a high-resolution version of Exhibit 4 in the outputs folder.
    plt.show()# Displays the completed chart.


### Section 3: Targeting Value and Recommendation ###

#Step 18: Set the business assumptions
contribution_margin = 40 #contribution margin before promotional discount ($40 per purchase)
discount = 10 #promotional discount amount ($10 per offer purchase)
eligible_customers = 50000 #total eligible customer population across the business
campaigns_per_year = 12 #number of comparable 30-day campaigns executed per year
annual_data_cost = 40000 #total annual data cost ($30,000 subscription + $10,000 integration/maintenance)

#Step 19: Create an empty list to store segment results
segment_results = [] #initialises list to store calculated metrics for each cluster

#Step 20: Identify the clusters created in Section 2
cluster_ids = sorted(df["Cluster"].unique()) #retrieves sorted array of unique cluster IDs [0, 1, 2, 3]

#Step 21: Calculate results separately for each segment
for cluster_id in cluster_ids: #loops through each customer segment individually
    segment = df[df["Cluster"] == cluster_id] #filters dataframe for current cluster
    treatment_segment = segment[segment["Treatment"] == 1] #filters treatment group customers in cluster
    control_segment = segment[segment["Treatment"] == 0] #filters control group customers in cluster

    n_t_segment = len(treatment_segment) #counts treatment group size in segment
    n_c_segment = len(control_segment) #counts control group size in segment
    p_t_segment = float(treatment_segment["Purchased_30d"].mean()) #calculates treatment purchase rate in segment
    p_c_segment = float(control_segment["Purchased_30d"].mean()) #calculates control purchase rate in segment

    absolute_effect_segment = p_t_segment - p_c_segment #calculates absolute treatment effect in decimal form
    profit_per_customer_segment = ((contribution_margin - discount) * p_t_segment) - (contribution_margin * p_c_segment)
    #calculates expected incremental profit per offer sent ($30 * p_T - $40 * p_C)

    target_segment = "Yes" if profit_per_customer_segment > 0 else "No" #targets segment only if profit per customer > 0
    segment_share = len(segment) / len(df) #calculates segment's share of 5,000 customer experimental sample
    projected_segment_size = eligible_customers * segment_share #projects segment size across 50,000 total eligible customers

    segment_results.append({ #appends segment metrics dictionary to results list
        "Cluster ID": cluster_id, #stores cluster ID
        "Segment": cluster_names[cluster_id], #stores segment
        "Treatment Count": n_t_segment, #stores treatment count
        "Control Count": n_c_segment, #stores control count
        "Treatment Purchase Rate (%)": p_t_segment * 100, #stores treatment rate formatted as percentage
        "Control Purchase Rate (%)": p_c_segment * 100, #stores control rate formatted as percentage
        "Absolute Effect (pp)": absolute_effect_segment * 100, #stores absolute effect in percentage points
        "Profit per Customer Offered": profit_per_customer_segment, #stores profit per offer sent ($)
        "Segment Share (%)": segment_share * 100, #stores sample share as percentage
        "Projected Segment Size": projected_segment_size, #stores projected customer population count
        "Target Segment": target_segment #stores binary targeting decision ("Yes" or "No")
    })

#Step 22: Convert segment results into DataFrame for Exhibit 5
exhibit_5 = pd.DataFrame(segment_results) #creates DataFrame from segment metrics list

#Step 23: Export Exhibit 5
exhibit_5.to_csv(output_path / "exhibit_5_segment_effects_profit.csv", index=False) #exports Exhibit 5 table to CSV

print("\nExhibit 5: Segment Effects and Profit") #prints table heading
print(exhibit_5.round(2).to_string(index=False)) #displays Exhibit 5 rounded to 2 decimal places

#Step 24: Calculate overall purchase rates for policy comparison
overall_treatment = df[df["Treatment"] == 1] #filters full treatment sample across all clusters
overall_control = df[df["Treatment"] == 0] #filters full control sample across all clusters
overall_p_t = float(overall_treatment["Purchased_30d"].mean()) #calculates overall treatment purchase rate (20.64%)
overall_p_c = float(overall_control["Purchased_30d"].mean()) #calculates overall control purchase rate (17.13%)

#Step 25: Calculate monthly profit under No Promotion policy
no_promotion_monthly = 0.0 #no promotion incurs zero incremental profit and zero discount costs

#Step 26: Calculate monthly profit under Blanket Promotion policy
blanket_profit_per_customer = ((contribution_margin - discount) * overall_p_t) - (contribution_margin * overall_p_c)
#calculates incremental profit per customer offered across overall population (-$0.6611 per customer)

blanket_monthly_profit = eligible_customers * blanket_profit_per_customer
#projects monthly profit across all 50,000 eligible customers (-$33,057.42)

#Step 27: Calculate monthly profit under Targeted Promotion policy
targeted_monthly_profit = sum(
    r["Projected Segment Size"] * r["Profit per Customer Offered"]
    for r in segment_results
    if r["Target Segment"] == "Yes"
) #sums projected monthly profit exclusively from segments where target decision is "Yes" ($40,146.11)

#Step 28: Calculate annual profit across all three policies
no_promotion_annual = no_promotion_monthly * campaigns_per_year #annual no-promotion profit ($0)
blanket_annual_profit = blanket_monthly_profit * campaigns_per_year #annual blanket promotion profit (-$396,689.01)
targeted_annual_profit = targeted_monthly_profit * campaigns_per_year #annual targeted promotion profit ($481,753.31)

#Step 29: Determine no-data benchmark
no_data_benchmark = max(no_promotion_annual, blanket_annual_profit)
#selects best option without external data: max($0, -$396,689.01) = $0 (No Promotion)

#Step 30: Calculate data value and break-even metrics
improvement_before_data_costs = targeted_annual_profit - no_data_benchmark
#measures incremental annual gain of targeting over no-data benchmark ($481,753.31)

net_annual_improvement = improvement_before_data_costs - annual_data_cost
#subtracts $40,000 annual data costs from targeting gain ($441,753.31)

break_even_data_cost = improvement_before_data_costs
#total annual data cost at which targeting breaks even with no-data benchmark ($481,753.31)

maximum_subscription_fee = break_even_data_cost - 10000
#maximum annual subscription fee before $10,000 integration cost ($471,753.31)

#Step 31: Create Policy and Data Value DataFrame for Exhibit 6
policy_results = [
    {"Policy / Metric": "No promotion", "Monthly Profit ($)": no_promotion_monthly, "Annual Profit ($)": no_promotion_annual},
    {"Policy / Metric": "Blanket promotion", "Monthly Profit ($)": blanket_monthly_profit, "Annual Profit ($)": blanket_annual_profit},
    {"Policy / Metric": "Targeted promotion", "Monthly Profit ($)": targeted_monthly_profit, "Annual Profit ($)": targeted_annual_profit},
    {"Policy / Metric": "Improvement before data costs", "Monthly Profit ($)": np.nan, "Annual Profit ($)": improvement_before_data_costs},
    {"Policy / Metric": "Annual data-related costs", "Monthly Profit ($)": np.nan, "Annual Profit ($)": annual_data_cost},
    {"Policy / Metric": "Net annual improvement after data costs", "Monthly Profit ($)": np.nan, "Annual Profit ($)": net_annual_improvement},
    {"Policy / Metric": "Break-even total annual data cost", "Monthly Profit ($)": np.nan, "Annual Profit ($)": break_even_data_cost},
    {"Policy / Metric": "Maximum justifiable subscription fee", "Monthly Profit ($)": np.nan, "Annual Profit ($)": maximum_subscription_fee}
] #organises all policy profits and financial valuation metrics into a list of dictionaries

exhibit_6 = pd.DataFrame(policy_results) #converts policy valuation metrics into DataFrame

#Step 32: Export Exhibit 6
exhibit_6.to_csv(output_path / "exhibit_6_policy_and_data_value.csv", index=False) #exports Exhibit 6 table to CSV

print("\nExhibit 6: Policy and Data Value") #prints table heading
print(exhibit_6.round(2).to_string(index=False)) #displays Exhibit 6 table rounded to 2 decimal places

#Step 33: Print executive recommendation statement
if net_annual_improvement > 0: #checks if net improvement after data costs is positive
    print("\nRecommendation: Subscribe to external data and adopt targeted promotion.") #prints recommendation
else:
    print("\nRecommendation: Do not subscribe to external data at quoted cost.") #prints alternative recommendation


### Section 4: Concluding Remarks and Implementation Guidelines ###

#Step 34: Generate summary statement of core numerical findings
conclusion_summary = pd.DataFrame({
    "Key Finding": [
        "No-Data Baseline Policy",
        "Blanket Promotion Profit",
        "Targeted Promotion Annual Profit",
        "Net Annual Value Created",
        "Break-Even Data Subscription Fee"
    ],
    "Value / Decision": [
        "No Promotion ($0 Annual Profit)",
        "-$396,689 Annual Net Loss",
        "$481,753 Gross Annual Profit",
        "$441,753 Net Profit After Costs",
        "$471,753 Max Annual Fee"
    ]
}) #organises executive key summary metrics into DataFrame

#Step 35: Export Section 4 summary table
conclusion_summary.to_csv(output_path / "section_4_conclusion_summary.csv", index=False) #exports summary table to CSV

print("\nSection 4: Concluding Summary Table") #prints section heading
print(conclusion_summary.to_string(index=False)) #displays conclusion summary table

print("\nSection 4 analysis completed successfully.") #confirms complete script execution